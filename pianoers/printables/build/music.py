"""Drawing helpers: staff, notes and keyboards as SVG. All positions come from pitch arithmetic."""
LETTERS = 'CDEFGAB'
KID = {'C': '#e5484d', 'D': '#f08c2e', 'E': '#d9a91a', 'F': '#3fa34d', 'G': '#1fa2b4', 'A': '#5b6ee1', 'B': '#c05fd0'}
INK = '#15191c'
TEAL = '#2e6475'
AMBER = '#f6b31e'

# SMuFL code points (Bravura)
G_CLEF, F_CLEF, WHOLE = '', '', ''
# Clef reference pitch (the line the clef sits on) and bottom-line pitch
CLEF = {'treble': {'glyph': G_CLEF, 'line': ('G', 4), 'bottom': ('E', 4)},
        'bass': {'glyph': F_CLEF, 'line': ('F', 3), 'bottom': ('G', 2)}}


def dia(letter, octave):
    """Diatonic step number: C0 = 0, D0 = 1 ... B0 = 6, C1 = 7."""
    return octave * 7 + LETTERS.index(letter)


def name(letter, octave):
    return f'{letter}{octave}'


def parse(n):
    return n[0], int(n[1:])


def white_range(lo, hi):
    """All white-key notes from lo to hi inclusive, e.g. ('C4','C6')."""
    a, b = dia(*parse(lo)), dia(*parse(hi))
    return [name(LETTERS[i % 7], i // 7) for i in range(a, b + 1)]


LANDMARK = {'C2': 'Low C', 'C3': 'Bass C', 'F3': 'Bass F', 'C4': 'Middle C', 'G4': 'Treble G', 'C5': 'Treble C', 'C6': 'High C'}


class Staff:
    """A five-line staff. y_bottom is the bottom line; s is the space between lines."""

    def __init__(self, clef, x, y_bottom, width, s):
        self.clef, self.x, self.yb, self.w, self.s = clef, x, y_bottom, width, s
        self.bottom = dia(*CLEF[clef]['bottom'])

    def y(self, note):
        return self.yb - (dia(*parse(note)) - self.bottom) * self.s / 2

    def lines(self, color=INK, sw=None):
        sw = sw or max(1.0, self.s * 0.1)
        return ''.join(f'<line x1="{self.x:.1f}" x2="{self.x + self.w:.1f}" y1="{self.yb - i * self.s:.1f}" y2="{self.yb - i * self.s:.1f}" stroke="{color}" stroke-width="{sw:.2f}"/>' for i in range(5))

    def clef_glyph(self, color=INK, dx=None):
        c = CLEF[self.clef]
        y = self.y(name(*c['line']))
        dx = self.s * 0.5 if dx is None else dx
        return f'<text x="{self.x + dx:.1f}" y="{y:.1f}" font-family="Bravura" font-size="{self.s * 4:.1f}" fill="{color}">{c["glyph"]}</text>'

    def ledgers(self, note, cx, color=INK):
        off = dia(*parse(note)) - self.bottom      # 0 = bottom line, 8 = top line
        half = self.s * 1.05
        sw = max(1.0, self.s * 0.12)
        out = []
        steps = range(-2, off - 1, -2) if off < 0 else range(10, off + 1, 2) if off > 8 else []
        for st in steps:
            yy = self.yb - st * self.s / 2
            out.append(f'<line x1="{cx - half:.1f}" x2="{cx + half:.1f}" y1="{yy:.1f}" y2="{yy:.1f}" stroke="{color}" stroke-width="{sw:.2f}"/>')
        return ''.join(out)

    def note(self, note, cx, color=INK, ledger_color=INK):
        """Whole note centred on cx."""
        w = self.s * 1.688   # SMuFL noteheadWhole width in staff spaces
        return self.ledgers(note, cx, ledger_color) + \
            f'<text x="{cx - w / 2:.1f}" y="{self.y(note):.1f}" font-family="Bravura" font-size="{self.s * 4:.1f}" fill="{color}" data-note="{note}">{WHOLE}</text>'


def has_black_after(letter):
    return letter in 'CDFGA'


def keyboard(notes, x, y, kw, kh, label=None, fill=None, label_color=None, stroke='#2b3439', black_label=False, font='S', radius=None):
    """White keys for `notes` (a white_range list) starting at x. label(note)->text or None.
    fill(note)->color or None for white keys. Returns (svg, centers dict)."""
    out, centers = [], {}
    r = radius if radius is not None else kw * 0.12
    for i, n in enumerate(notes):
        kx = x + i * kw
        centers[n] = kx + kw / 2
        f = (fill(n) if fill else None) or '#ffffff'
        out.append(f'<rect x="{kx:.1f}" y="{y:.1f}" width="{kw:.1f}" height="{kh:.1f}" rx="{r:.1f}" fill="{f}" stroke="{stroke}" stroke-width="1.2"/>')
    bw, bh = kw * 0.6, kh * 0.6
    for i, n in enumerate(notes[:-1]):
        if has_black_after(n[0]):
            bx = x + (i + 1) * kw - bw / 2
            out.append(f'<rect x="{bx:.1f}" y="{y:.1f}" width="{bw:.1f}" height="{bh:.1f}" rx="{r * 0.6:.1f}" fill="#1a2226"/>')
            if black_label:
                sharp = n[0] + '♯'
                flat = notes[i + 1][0] + '♭'
                fs = bw * 0.36
                out.append(f'<text x="{bx + bw / 2:.1f}" y="{y + bh * 0.52:.1f}" text-anchor="middle" font-family="{font}" font-size="{fs:.1f}" font-weight="700" fill="#ffffff">{sharp}</text>'
                           f'<text x="{bx + bw / 2:.1f}" y="{y + bh * 0.52 + fs * 1.15:.1f}" text-anchor="middle" font-family="{font}" font-size="{fs:.1f}" font-weight="700" fill="#ffffff">{flat}</text>')
    if label:
        for n in notes:
            t = label(n)
            if t:
                col = label_color(n) if label_color else INK
                out.append(f'<text x="{centers[n]:.1f}" y="{y + kh - kw * 0.28:.1f}" text-anchor="middle" font-family="{font}" font-size="{kw * 0.42:.1f}" font-weight="800" fill="{col}">{t}</text>')
    return ''.join(out), centers


def full_keyboard_rows():
    """The 88 keys, A0 to C8, split into three rows."""
    return [white_range('A0', 'B2'), white_range('C3', 'B5'), white_range('C6', 'C8')]
