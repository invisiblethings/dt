/* Piano Finder. Loaded by main.js only on pages with <div data-piano-finder>.
   Catalog: src/finder/pianos.json (bundled into assets/js/finder.js by build.sh). */
import catalog from './pianos.json';

(function () {
    'use strict';
    var root = document.querySelector('[data-piano-finder]');
    if (!root || root.getAttribute('data-ready')) return;
    root.setAttribute('data-ready', '1');

    /* Result links (?pf=...) must never be indexed; the plain /piano-finder/ page stays indexable. */
    function noindexResults() {
        if (!/[?&]pf=/.test(location.search)) return;
        var m = document.querySelector('meta[name="robots"]');
        if (!m) { m = document.createElement('meta'); m.name = 'robots'; document.head.appendChild(m); }
        if (!/noindex/.test(m.content)) m.content = 'noindex, follow' + (m.content ? ', ' + m.content : '');
    }
    noindexResults();

    var PIANOS = catalog.pianos.filter(function (p) { return !p.hidden; });
    var byId = {};
    PIANOS.forEach(function (p) { byId[p.id] = p; });

    /* ---------- Questions ---------- */
    var STEPS = [
        { key: 'who', q: 'Who is the piano for?', opts: [
            ['beginner', 'Me, I\'m new to piano'], ['returning', 'Me, coming back after years'],
            ['intermediate', 'Me, I play already'], ['advanced', 'Me, I\'m an advanced player'], ['child', 'My child']] },
        { key: 'budget', q: 'What\'s your budget for the piano itself?', opts: [
            ['b1', 'Up to $450'], ['b2', '$450 to $650'], ['b3', '$650 to $1,000'], ['b4', '$1,000 to $2,500'],
            ['b5', '$2,500 and up'], ['unsure', 'Not sure, suggest one']] },
        { key: 'place', q: 'Where will it live?', opts: [
            ['apartment', 'A small apartment', 'neighbors, little space'], ['move', 'I\'ll move it around', 'between rooms or homes'],
            ['home', 'One spot at home', 'looks matter'], ['stage', 'Gigs, band or church', 'a stage piano']] },
        { key: 'prio', q: 'What matters most to you?', multi: 2, hint: 'Pick up to two.', opts: [
            ['feel', 'Real piano feel'], ['sound', 'Beautiful sound'], ['apps', 'Bluetooth & apps'],
            ['quiet', 'Quiet for others'], ['light', 'Light & slim'], ['furniture', 'Looks like furniture']] },
        { key: 'learn', q: 'How will you learn or practice?', opts: [
            ['app', 'With an app', 'Skoove, Simply Piano…'], ['teacher', 'With a teacher'],
            ['self', 'Teaching myself', 'books, courses, YouTube'], ['play', 'I already play', 'just need a piano']] },
        { key: 'setup', q: 'Do you need a stand and bench too?', opts: [
            ['all', 'Yes, I need everything'], ['stand', 'I already have a stand'], ['unsure', 'Not sure']] }
    ];
    var BUDGET = { b1: [0, 450], b2: [450, 650], b3: [650, 1000], b4: [1000, 2500], b5: [2500, 8000] };
    var LABEL = {
        feel: 'real piano feel', sound: 'sound', apps: 'Bluetooth & apps', quiet: 'quiet practice', light: 'light & slim', furniture: 'looks'
    };
    var STRENGTH = {
        feel: 'Better key feel', sound: 'Better sound', apps: 'Better for apps', quiet: 'Quieter', light: 'Lighter & slimmer', furniture: 'Looks more like furniture'
    };

    /* ---------- Learning pairings (reviews on this site) ---------- */
    var LEARN = {
        appKid: { name: 'Simply Piano', url: '/simply-piano-review-the-honest-truth-about-learning-piano-with-an-app/', why: 'game-style lessons that keep kids practicing' },
        app: { name: 'Skoove', url: '/skoove-review/', why: 'it listens to what you play and gives instant feedback' },
        teacher: { name: 'Piano Marvel', url: '/piano-marvel-review/', why: 'for sight-reading practice between lessons' },
        self: { name: 'Pianoforall', url: '/pianoforall-review/', why: 'a one-time-price course that gets adults playing chords and songs fast' },
        play: { name: 'Pianote', url: '/pianote-review/', why: 'a big video-lesson library when you want to keep improving' }
    };

    /* ---------- Accessories: typical US prices; untagged search links ---------- */
    var ACC = {
        stand: { name: 'Keyboard stand', lo: 30, hi: 60, url: 'https://www.amazon.com/s?k=adjustable+keyboard+stand+88+key' },
        bench: { name: 'Adjustable piano bench', lo: 40, hi: 100, url: 'https://www.amazon.com/s?k=adjustable+piano+bench' },
        phones: { name: 'Closed-back headphones', lo: 40, hi: 100, url: 'https://www.amazon.com/s?k=closed+back+studio+headphones' }
    };

    /* ---------- Helpers ---------- */
    function esc(s) { return String(s == null ? '' : s).replace(/[&<>"']/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]; }); }
    function money(n) { return '$' + Math.round(n).toLocaleString('en-US'); }
    function track(action, extra) {
        try {
            var o = { event: 'piano_finder', pf_action: action };
            for (var k in extra || {}) o[k] = extra[k];
            (window.dataLayer = window.dataLayer || []).push(o);
        } catch (e) { /* ignore */ }
    }
    function isAmazon(u) { return /amzn\.to|link\.amazon|amazon\.com/.test(u); }
    function buyLabel(p) {
        if (!isAmazon(p.buy)) return 'Check the price at ' + p.store;
        return Date.now() < Date.UTC(2027, 0, 1, 8) ? 'Check Current Deal on Amazon' : 'View on Amazon';
    }
    function levelOf(a) { return a.who === 'child' ? 'beginner' : a.who; }
    function budgetOf(a) {
        if (a.budget && a.budget !== 'unsure') return BUDGET[a.budget];
        return { beginner: BUDGET.b2, child: BUDGET.b2, returning: BUDGET.b3, intermediate: BUDGET.b4, advanced: BUDGET.b4 }[a.who] || BUDGET.b2;
    }
    function typeOk(p, a) {
        if (a.place === 'stage') return p.type === 'stage';
        if (p.type === 'stage') return false;
        if (a.place === 'move' && p.type === 'console') return false;
        return true;
    }

    /* ---------- Scoring ---------- */
    function weights(a) {
        var w = { feel: 2, sound: 1.5, speakers: 0.5, quiet: 0.5, light: 0.5, furniture: 0.3, apps: 0.5, grow: 1 };
        (a.prio || []).forEach(function (k) { w[k] += 4; });
        if (a.place === 'apartment') { w.quiet += 2; w.light += 1.5; }
        if (a.place === 'move') w.light += 4;
        if (a.place === 'home') w.furniture += 1.5;
        if (a.place === 'stage') { w.feel += 2; w.sound += 1; w.furniture = 0; }
        var lv = { child: { grow: 1.5, apps: 1 }, beginner: { grow: 0.5 }, returning: { feel: 1 }, intermediate: { grow: 2, feel: 1 }, advanced: { grow: 3, feel: 3, sound: 1 } }[a.who] || {};
        for (var k in lv) w[k] += lv[k];
        if (a.learn === 'app') w.apps += 3;
        if (a.learn === 'teacher') w.feel += 1.5;
        if (a.learn === 'self') w.apps += 1;
        if (a.learn === 'play') w.feel += 1;
        return w;
    }
    function mid(p) { return (p.min + p.max) / 2; }
    function fits(p, b, tol) { var m = mid(p); return m <= b[1] * tol && m >= b[0] * 0.5; }
    function score(p, a, w) {
        var s = 0;
        for (var k in w) s += (p.r[k] || 0) * w[k];
        var b = budgetOf(a);
        if (mid(p) <= b[1]) s += 4;
        s += 6 * Math.min(1, mid(p) / b[1]);
        if (a.learn === 'app' && p.bt === 'none') s -= 3;
        if (!levelOk(p, a)) s -= 8;
        return s;
    }
    function levelOk(p, a) { return a.place === 'stage' || p.levels.indexOf(levelOf(a)) >= 0; }
    function cheapest(list) { return list.slice().sort(function (x, y) { return x.min - y.min; })[0]; }

    function recommend(a) {
        var w = weights(a), b = budgetOf(a);
        var pool = PIANOS.filter(function (p) { return typeOk(p, a); });
        pool.forEach(function (p) { p._s = score(p, a, w); });
        var suits = pool.filter(function (p) { return levelOk(p, a); });
        var note = '', saveFor = null;
        var cand = suits.filter(function (p) { return fits(p, b, 1); });
        if (!cand.length) cand = suits.filter(function (p) { return fits(p, b, 1.1); });
        if (!cand.length && a.place !== 'stage') {
            cand = pool.filter(function (p) { return mid(p) <= b[1] * 1.1; });
            if (cand.length) {
                saveFor = cheapest(suits);
                note = 'Pianos I\'d recommend for ' + (levelOf(a) === 'advanced' ? 'advanced' : 'experienced') + ' players start at about ' + money(saveFor.min) + '. Within your budget, this is the strongest choice.';
            }
        }
        if (!cand.length) {
            cand = [cheapest(suits.length ? suits : pool)];
            note = a.place === 'stage'
                ? 'Stage pianos cost more than your budget. This is the most affordable one I\'d recommend.'
                : 'Nothing I recommend fits that budget. This is the closest.';
        }
        cand.sort(function (x, y) { return y._s - x._s || x.min - y.min; });
        var best = cand[0];
        var used = {}; used[best.id] = 1;
        var alts = [];
        function add(p, label) { if (p && !used[p.id] && alts.length < 2) { used[p.id] = 1; alts.push({ p: p, label: label }); } }

        var p1 = (a.prio || [])[0];
        if (p1) {
            add(cand.filter(function (p) { return !used[p.id] && (p.r[p1] || 0) > (best.r[p1] || 0); })
                .sort(function (x, y) { return (y.r[p1] - x.r[p1]) || (y._s - x._s); })[0], STRENGTH[p1]);
        }
        if (saveFor) add(saveFor, 'Worth saving for');
        add(suits.filter(function (p) { return !used[p.id] && p.max < best.min * 0.9 && p._s >= best._s * 0.8; })
            .sort(function (x, y) { return y._s - x._s; })[0], 'Spend less');
        if (a.budget !== 'b5') {
            add(suits.filter(function (p) { return !used[p.id] && mid(p) > b[1] && mid(p) <= b[1] * 1.4; })
                .sort(function (x, y) { return y._s - x._s; })[0], 'Worth stretching for');
        }
        cand.forEach(function (p) { add(p, 'Also a great fit'); });
        suits.slice().sort(function (x, y) { return Math.abs(mid(x) - mid(best)) - Math.abs(mid(y) - mid(best)); })
            .forEach(function (p) { add(p, mid(p) > mid(best) ? 'If you can spend more' : 'Spend less'); });
        return { best: best, alts: alts, note: note };
    }

    function whyFits(p, a) {
        var keys = (a.prio || []).slice();
        if (a.place === 'apartment') keys.push('quiet', 'light');
        if (a.place === 'move') keys.push('light');
        if (a.place === 'home') keys.push('furniture');
        if (a.learn === 'app') keys.push('apps');
        keys.push('feel', 'sound');
        var out = [], seen = {};
        keys.forEach(function (k) { if (!seen[k] && p.why[k] && out.length < 3) { seen[k] = 1; out.push(p.why[k]); } });
        return out;
    }

    function whyNot(rec, a) {
        var shown = {}; shown[rec.best.id] = 1; rec.alts.forEach(function (x) { shown[x.p.id] = 1; });
        var b = budgetOf(a), out = [];
        ['yamaha-p-145bt', 'roland-fp-10', 'roland-fp-30x', 'kawai-es60', 'casio-px-s1100'].forEach(function (id) {
            var p = byId[id];
            if (!p || shown[id] || out.length >= 2) return;
            var r = '';
            if (a.place === 'stage') return;
            if (mid(p) > b[1]) r = 'it costs more than your budget (' + p.price + ')';
            else if (!levelOk(p, a)) r = 'it\'s a beginner piano, and you\'d outgrow it quickly';
            else {
                var ks = (a.prio || []).concat(a.learn === 'app' ? ['apps'] : [], a.place === 'move' ? ['light'] : []);
                for (var i = 0; i < ks.length && !r; i++) if (p.cons && p.cons[ks[i]]) r = p.cons[ks[i]];
            }
            if (r) out.push({ p: p, r: r });
        });
        return out;
    }

    function setupCost(p, a) {
        if (a.setup === 'stand') return { items: [ACC.bench, ACC.phones], text: 'You have a stand, so add a bench and headphones.' };
        if (p.type === 'console') return { items: [ACC.bench, ACC.phones], text: 'The stand and three pedals are built in. Check whether a bench is included; many consoles come with one.' };
        var t = p.type === 'stage' ? 'Stage pianos need a sturdy stand, and an amp or PA for gigs (not included below).' : 'Portable pianos need a stand. A sustain pedal is usually in the box.';
        return { items: [ACC.stand, ACC.bench, ACC.phones], text: t };
    }

    /* ---------- State, URL ---------- */
    var answers = {}, step = 0, returnToResults = false;
    function encode(a) { return [a.who, a.budget, a.place, (a.prio || []).join('-'), a.learn, a.setup].join('.'); }
    function decode(s) {
        var v = String(s || '').split('.');
        if (v.length !== 6) return null;
        var a = { who: v[0], budget: v[1], place: v[2], prio: v[3] ? v[3].split('-').slice(0, 2) : [], learn: v[4], setup: v[5] };
        for (var i = 0; i < STEPS.length; i++) {
            var st = STEPS[i], ok = st.opts.map(function (o) { return o[0]; });
            var val = a[st.key];
            if (st.multi) { if (!val.length || val.some(function (x) { return ok.indexOf(x) < 0; })) return null; }
            else if (ok.indexOf(val) < 0) return null;
        }
        return a;
    }
    function shareUrl() { return location.origin + location.pathname + '?pf=' + encode(answers); }

    /* ---------- Icons ---------- */
    var ICON = {
        beginner: '<path d="M12 21v-9"/><path d="M12 12c0-4.4 3-7 7.5-7 0 4.4-3 7-7.5 7z"/><path d="M12 14.5c0-3.3-2.3-5.5-6.5-5.5 0 3.3 2.3 5.5 6.5 5.5z"/>',
        returning: '<path d="M4 12a8 8 0 1 0 2.4-5.7"/><path d="M4 3.5V8h4.5"/>',
        intermediate: '<path d="M9 18V6l10-2v12"/><circle cx="6.5" cy="18" r="2.5"/><circle cx="16.5" cy="16" r="2.5"/>',
        advanced: '<path d="M12 3.2l2.6 5.4 5.9.8-4.3 4.1 1 5.9L12 16.6l-5.2 2.8 1-5.9-4.3-4.1 5.9-.8z"/>',
        child: '<circle cx="12" cy="12" r="8.5"/><path d="M8.6 14.2c1.9 2.1 4.9 2.1 6.8 0"/><path d="M9.2 9.6h.01M14.8 9.6h.01" stroke-width="2.6"/>',
        unsure: '<circle cx="12" cy="12" r="8.5"/><path d="M9.7 9.4a2.4 2.4 0 0 1 4.6.9c0 1.6-2.3 2.1-2.3 3.6"/><path d="M12 17.1h.01" stroke-width="2.6"/>',
        apartment: '<path d="M5 21V4h10v17"/><path d="M15 9h4v12"/><path d="M8.5 8h.01M11.5 8h.01M8.5 12h.01M11.5 12h.01M8.5 16h.01M11.5 16h.01" stroke-width="2.4"/><path d="M3 21h18"/>',
        move: '<path d="M3.5 8h14l-3.5-3.5"/><path d="M20.5 16h-14l3.5 3.5"/>',
        home: '<path d="M3.5 11 12 4l8.5 7"/><path d="M5.5 9.5V20h13V9.5"/><path d="M10 20v-5.5h4V20"/>',
        stage: '<rect x="9" y="2.5" width="6" height="11" rx="3"/><path d="M6 11a6 6 0 0 0 12 0"/><path d="M12 17v4M8.5 21h7"/>',
        feel: '<rect x="2.5" y="5" width="19" height="14" rx="2"/><path d="M7.5 5v14M12 5v14M16.5 5v14"/><path d="M6 5h3v7H6zM15 5h3v7h-3z" fill="currentColor"/>',
        sound: '<path d="M4 9.5v5h3.5L12 18.5v-13L7.5 9.5z"/><path d="M15.5 9a4.5 4.5 0 0 1 0 6M18.3 6.3a8.3 8.3 0 0 1 0 11.4"/>',
        apps: '<path d="M7 7.5 17 16.5 12 20.5V3.5l5 4L7 16.5"/>',
        quiet: '<path d="M4 15v-2.5a8 8 0 0 1 16 0V15"/><rect x="3" y="14" width="4.5" height="6.5" rx="1.6"/><rect x="16.5" y="14" width="4.5" height="6.5" rx="1.6"/>',
        light: '<path d="M20 4C11 4 5.5 9.5 5 19.5"/><path d="M5 19.5c6.5 0 11.5-3.5 13.5-10"/><path d="M8.5 15h5.5"/>',
        furniture: '<path d="M5 11.5V8a2 2 0 0 1 2-2h10a2 2 0 0 1 2 2v3.5"/><path d="M3 11.5h18V17H3z"/><path d="M5.5 17v3M18.5 17v3"/>',
        app: '<rect x="6.5" y="2.5" width="11" height="19" rx="2.5"/><path d="M10.5 18.5h3"/>',
        teacher: '<circle cx="8" cy="7.5" r="3"/><path d="M2.5 21v-1.5a5.5 5.5 0 0 1 11 0V21"/><path d="M13.5 3.5h8v8.5h-5"/>',
        self: '<path d="M4 5.5A2.5 2.5 0 0 1 6.5 3H20v15.5H6.5A2.5 2.5 0 0 0 4 21z"/><path d="M4 21V5.5"/><path d="M9 8h6.5"/>',
        play: '<circle cx="12" cy="12" r="8.5"/><path d="M10 8.3 15.5 12 10 15.7z" fill="currentColor"/>',
        all: '<rect x="3.5" y="3.5" width="17" height="17" rx="3"/><path d="m8 12.3 2.8 2.8L16.3 9"/>',
        stand: '<path d="M2.5 8h19"/><path d="M6.5 8 17 20.5M17.5 8 7 20.5"/>'
    };
    function icon(st, v) {
        if (st.key === 'budget' && v !== 'unsure') {
            var n = +v.slice(1);
            return '<span class="pz-pf-ico pz-pf-meter" aria-hidden="true">' + [1, 2, 3, 4, 5].map(function (i) { return '<i' + (i <= n ? ' class="on"' : '') + '></i>'; }).join('') + '</span>';
        }
        var key = st.key === 'learn' && v === 'play' ? 'play' : (st.key === 'who' && v === 'intermediate' ? 'intermediate' : v);
        return '<span class="pz-pf-ico" aria-hidden="true"><svg viewBox="0 0 24 24" width="26" height="26" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">' + (ICON[key] || ICON.unsure) + '</svg></span>';
    }

    /* ---------- Sound (off unless the visitor turns it on) ---------- */
    var NOTES = [261.63, 293.66, 329.63, 349.23, 392.0, 440.0], NAMES = ['C', 'D', 'E', 'F', 'G', 'A'];
    var soundOn = false, ac = null;
    try { soundOn = localStorage.getItem('pz-pf-sound') === '1'; } catch (e) { /* ignore */ }
    function pluck(f, t, vol) {
        var o = ac.createOscillator(), o2 = ac.createOscillator(), g = ac.createGain(), g2 = ac.createGain();
        o.type = 'triangle'; o2.type = 'sine'; o.frequency.value = f; o2.frequency.value = f * 2; g2.gain.value = 0.3;
        o.connect(g); o2.connect(g2); g2.connect(g); g.connect(ac.destination);
        g.gain.setValueAtTime(0.0001, t); g.gain.exponentialRampToValueAtTime(vol || 0.18, t + 0.012); g.gain.exponentialRampToValueAtTime(0.0001, t + 1.6);
        o.start(t); o2.start(t); o.stop(t + 1.7); o2.stop(t + 1.7);
    }
    function play(freqs, gap) {
        if (!soundOn) return;
        try {
            ac = ac || new (window.AudioContext || window.webkitAudioContext)();
            if (ac.state === 'suspended') ac.resume();
            var t = ac.currentTime + 0.01;
            freqs.forEach(function (f, i) { pluck(f, t + i * (gap || 0), 0.16); });
        } catch (e) { /* no audio */ }
    }
    function soundBtn() {
        return '<button type="button" class="pz-pf-sound" data-sound aria-pressed="' + soundOn + '" title="Piano sounds">' +
            '<svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M4 9.5v5h3.5L12 18.5v-13L7.5 9.5z"/>' +
            (soundOn ? '<path d="M15.5 9a4.5 4.5 0 0 1 0 6M18.3 6.3a8.3 8.3 0 0 1 0 11.4"/>' : '<path d="m16 9.5 5 5M21 9.5l-5 5"/>') + '</svg>' +
            '<span>' + (soundOn ? 'Sound on' : 'Sound off') + '</span></button>';
    }
    function wireSound() {
        var b = root.querySelector('[data-sound]');
        if (b) b.addEventListener('click', function () {
            soundOn = !soundOn;
            try { localStorage.setItem('pz-pf-sound', soundOn ? '1' : '0'); } catch (e) { /* ignore */ }
            b.outerHTML = soundBtn(); wireSound();
            if (soundOn) play([NOTES[0], NOTES[2], NOTES[4]], 0.06);
        });
    }

    /* ---------- Render: questions ---------- */
    function answered(st) { var v = answers[st.key]; return st.multi ? !!(v && v.length) : !!v; }
    function keysBar() {
        return '<div class="pz-pf-keys" aria-label="Progress: question ' + (step + 1) + ' of ' + STEPS.length + '">' +
            STEPS.map(function (st, i) {
                var done = answered(st), now = i === step, can = !now && (done || i < step);
                return '<button type="button" class="pz-pf-key' + (done ? ' is-done' : '') + (now ? ' is-now' : '') + '" data-jump="' + i + '"' +
                    (can ? '' : ' tabindex="-1"') + ' aria-label="Question ' + (i + 1) + (done ? ', answered' : '') + (now ? ', current' : '') + '"' + (now ? ' aria-current="step"' : '') + '><span>' + NAMES[i] + '</span></button>';
            }).join('') +
            [1, 2, 4, 5].map(function (x) { return '<i class="pz-pf-bk" style="--x:' + x + '"></i>'; }).join('') + '</div>';
    }
    var lastStep = -1;
    function renderStep() {
        var st = STEPS[step];
        var sel = answers[st.key];
        var dir = step >= lastStep ? 'next' : 'prev'; lastStep = step;
        var cols = st.opts.length === 4 || st.opts.length === 6 ? ' cols-2' : (st.opts.length === 5 ? ' cols-5' : ' cols-3');
        var html = '<div class="pz-pf-step is-' + dir + '">' +
            '<div class="pz-pf-top">' + keysBar() + soundBtn() + '</div>' +
            '<p class="pz-pf-count">Question ' + (step + 1) + ' of ' + STEPS.length + '</p>' +
            '<h2 class="pz-pf-q" tabindex="-1">' + esc(st.q) + '</h2>' +
            '<p class="pz-pf-hint">' + esc(st.hint || 'Tap the one that fits best.') + '</p>' +
            '<div class="pz-pf-opts' + cols + '" role="group" aria-label="' + esc(st.q) + '">' +
            st.opts.map(function (o, i) {
                var on = st.multi ? (sel || []).indexOf(o[0]) >= 0 : sel === o[0];
                return '<button type="button" class="pz-pf-opt' + (on ? ' is-on' : '') + '" data-v="' + o[0] + '" aria-pressed="' + on + '" style="--i:' + i + '">' +
                    icon(st, o[0]) + '<span class="pz-pf-txt"><b>' + esc(o[1]) + '</b>' + (o[2] ? '<small>' + esc(o[2]) + '</small>' : '') + '</span>' +
                    '<kbd aria-hidden="true">' + (i + 1) + '</kbd></button>';
            }).join('') + '</div>' +
            '<div class="pz-pf-nav">' +
            (step > 0 ? '<button type="button" class="pz-pf-back">← Back</button>' : '<span class="pz-pf-kbhint">Tip: press 1–' + st.opts.length + ' on your keyboard</span>') +
            (st.multi ? '<button type="button" class="pz-btn pz-btn-buy pz-pf-next"' + ((sel || []).length ? '' : ' disabled') + '>' + (returnToResults ? 'Show my piano' : 'Next') + ' →</button>' : '') +
            '</div></div>';
        root.innerHTML = html;
        var h = root.querySelector('.pz-pf-q');
        if (started) h.focus({ preventScroll: true });
        root.querySelectorAll('.pz-pf-opt').forEach(function (b) {
            b.addEventListener('click', function () { choose(st, b.getAttribute('data-v'), b); });
        });
        root.querySelectorAll('[data-jump]').forEach(function (b) {
            b.addEventListener('click', function () {
                var i = +b.getAttribute('data-jump');
                if (i === step || !(answered(STEPS[i]) || i < step)) return;
                step = i; renderStep();
            });
        });
        var back = root.querySelector('.pz-pf-back');
        if (back) back.addEventListener('click', function () { step--; renderStep(); });
        var next = root.querySelector('.pz-pf-next');
        if (next) next.addEventListener('click', advance);
        wireSound();
    }
    var started = false, busy = false;
    function choose(st, v, b) {
        if (busy) return;
        if (!started) { started = true; track('start'); }
        if (st.multi) {
            var cur = (answers[st.key] || []).slice(), i = cur.indexOf(v);
            if (i >= 0) cur.splice(i, 1); else { cur.push(v); if (cur.length > st.multi) cur.shift(); play([NOTES[step] * (cur.length === 2 ? 1.25 : 1)]); }
            answers[st.key] = cur;
            track('answer', { pf_step: st.key, pf_value: cur.join('-') });
            lastStep = step; renderStep(); lastStep = step;
            var s = root.querySelector('.pz-pf-step'); if (s) s.className = 'pz-pf-step';
            return;
        }
        answers[st.key] = v;
        track('answer', { pf_step: st.key, pf_value: v });
        play([NOTES[step]]);
        root.querySelectorAll('.pz-pf-opt').forEach(function (x) { x.classList.toggle('is-on', x === b); x.setAttribute('aria-pressed', x === b); });
        var k = root.querySelector('.pz-pf-key.is-now'); if (k) k.classList.add('is-done');
        busy = true;
        setTimeout(function () { busy = false; advance(); }, reduced ? 0 : 230);
    }
    function advance() {
        if (returnToResults || step >= STEPS.length - 1) { returnToResults = false; showResults(true); return; }
        step++; renderStep();
    }
    var reduced = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
    document.addEventListener('keydown', function (e) {
        if (e.ctrlKey || e.metaKey || e.altKey || /input|textarea|select/i.test((e.target.tagName || ''))) return;
        var stepEl = root.querySelector('.pz-pf-step');
        if (!stepEl) return;
        var r = root.getBoundingClientRect();
        if (r.bottom < 80 || r.top > window.innerHeight - 80) return;
        var n = parseInt(e.key, 10);
        var opts = root.querySelectorAll('.pz-pf-opt');
        if (n >= 1 && n <= opts.length) { e.preventDefault(); opts[n - 1].click(); }
        else if (e.key === 'Enter' && e.target === document.body) { var nx = root.querySelector('.pz-pf-next'); if (nx && !nx.disabled) { e.preventDefault(); nx.click(); } }
    });

    /* ---------- Render: results ---------- */
    var DIM = { feel: 'Key feel', sound: 'Piano sound', speakers: 'Speakers', quiet: 'Quiet practice', light: 'Light & slim', furniture: 'Looks', apps: 'Bluetooth & apps', grow: 'Room to grow' };
    function dims(p, a) {
        var keys = (a.prio || []).slice();
        if (a.place === 'apartment') keys.push('quiet', 'light');
        if (a.place === 'move') keys.push('light');
        if (a.place === 'home') keys.push('furniture');
        if (a.learn === 'app') keys.push('apps');
        keys.push('feel', 'sound', 'grow', 'speakers');
        var out = [], seen = {};
        keys.forEach(function (k) { if (!seen[k] && p.r[k] > 0 && out.length < 4) { seen[k] = 1; out.push(k); } });
        return out;
    }
    function bars(p, a) {
        return '<ul class="pz-pf-bars">' + dims(p, a).map(function (k) {
            var v = p.r[k];
            return '<li><span>' + DIM[k] + ((a.prio || []).indexOf(k) >= 0 ? ' <em>your priority</em>' : '') + '</span>' +
                '<span class="pz-pf-bar" role="img" aria-label="' + v + ' out of 5">' + [1, 2, 3, 4, 5].map(function (i) { return '<i' + (i <= v ? ' class="on"' : '') + ' style="--d:' + i + '"></i>'; }).join('') + '</span></li>';
        }).join('') + '</ul>';
    }
    function btn(p, cls, where) {
        var amazon = isAmazon(p.buy);
        return '<a class="pz-btn ' + cls + '" href="' + esc(p.buy) + '" target="_blank" rel="' + (amazon ? 'sponsored nofollow noopener' : 'nofollow noopener') + '" data-pf-click="' + esc(p.id) + '" data-pf-where="' + where + '">' + esc(buyLabel(p)) + '</a>';
    }
    function pic(p, cls) {
        if (p.img) return '<img class="' + cls + '" src="' + esc(p.img) + '" alt="' + esc(p.name) + '" loading="lazy" width="600" height="600">';
        return '<div class="' + cls + ' pz-pf-noimg" aria-hidden="true"><span>' + esc(p.brand) + '</span></div>';
    }
    function summary() {
        return '<ul class="pz-pf-chips">' + STEPS.map(function (st, i) {
            var v = answers[st.key];
            var lab = st.multi ? v.map(function (x) { return st.opts.filter(function (o) { return o[0] === x; })[0][1]; }).join(' + ')
                : st.opts.filter(function (o) { return o[0] === v; })[0][1];
            return '<li><button type="button" data-step="' + i + '" aria-label="Change: ' + esc(st.q) + ' (' + esc(lab) + ')"><span class="pz-pf-chipn">' + NAMES[i] + '</span>' + esc(lab) + '</button></li>';
        }).join('') + '</ul>';
    }
    var ICO_SHARE = {
        copy: '<rect x="8" y="8" width="12" height="12" rx="2.5"/><path d="M16 8V6a2 2 0 0 0-2-2H6a2 2 0 0 0-2 2v8a2 2 0 0 0 2 2h2"/>',
        native: '<path d="M12 3v12M7.5 7.5 12 3l4.5 4.5"/><path d="M5 12v7a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2v-7"/>',
        whatsapp: '<path d="M4 20l1.3-4A8 8 0 1 1 8 18.8z"/><path d="M9.5 9.2c.3 2 2.3 4.2 4.6 4.8l1-1.1 1.6.8c-.2.9-1 1.6-2 1.6-3.2-.3-6-3-6.3-6.3 0-1 .7-1.8 1.6-2l.8 1.6z"/>',
        facebook: '<path d="M14 21v-7.5h2.6l.4-3h-3V8.6c0-.9.3-1.5 1.5-1.5H17V4.4a20 20 0 0 0-2.3-.1c-2.3 0-3.8 1.4-3.8 3.9v2.3H8.3v3h2.6V21"/>',
        x: '<path d="M4 4l16 16M20 4 4 20" />',
        email: '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3.5 6 8.5 7 8.5-7"/>'
    };
    function sIco(k) { return '<svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">' + ICO_SHARE[k] + '</svg>'; }
    function showResults(fromQuiz) {
        var rec = recommend(answers), p = rec.best;
        var fits = whyFits(p, answers), nots = whyNot(rec, answers), setup = setupCost(p, answers);
        var accLo = 0, accHi = 0;
        setup.items.forEach(function (x) { accLo += x.lo; accHi += x.hi; });
        var learn = answers.learn === 'app' && answers.who === 'child' ? LEARN.appKid : LEARN[answers.learn];
        var connect = answers.learn === 'app'
            ? (p.bt === 'midi' || p.bt === 'both' ? ' It connects to the ' + p.name + ' over Bluetooth.' : ' Connect it to the ' + p.name + ' with a USB cable.')
            : '';
        var notes = '<div class="pz-pf-float" aria-hidden="true">' + ['♪', '♫', '♩', '♬', '♪', '♫', '♩', '♪'].map(function (n, i) { return '<span style="--n:' + i + '">' + n + '</span>'; }).join('') + '</div>';
        var html =
            '<div class="pz-pf-results' + (fromQuiz ? ' is-fresh' : '') + '">' +
            (!fromQuiz ? '<div class="pz-pf-sharedbar"><p><b>Someone shared their Piano Finder result.</b> Want a match of your own?</p><button type="button" class="pz-btn pz-btn-buy pz-btn-sm" data-restart>Take the quiz</button></div>' : '') +
            '<section class="pz-pf-reveal" aria-labelledby="pz-pf-best-h">' + notes +
            '<div class="pz-pf-reveal-grid"><div class="pz-pf-spot">' + pic(p, 'pz-pf-img') + '</div>' +
            '<div class="pz-pf-reveal-txt"><p class="pz-pf-kicker">' + (fromQuiz ? 'Your best match' : 'Their best match') + '</p>' +
            '<h2 id="pz-pf-best-h" tabindex="-1">' + esc(p.name) + '</h2>' +
            '<p class="pz-pf-price">' + esc(p.price) + '</p>' +
            (p.quote ? '<blockquote class="pz-pf-quote"><p>“' + esc(p.note) + '”</p><cite>Katarina, piano teacher since 2001</cite></blockquote>'
                : '<p class="pz-pf-take"><b>My take:</b> ' + esc(p.note) + '</p>') +
            '<div class="pz-pf-ctas">' + btn(p, 'pz-btn-buy', 'best') + '<a class="pz-btn pz-pf-ghost" href="' + esc(p.review) + '" data-pf-review="' + esc(p.id) + '">Read my review</a></div>' +
            '</div></div></section>' +
            (rec.note ? '<p class="pz-pf-note">' + esc(rec.note) + '</p>' : '') +
            '<div class="pz-pf-detail">' +
            '<section class="pz-pf-card"><h3>Why it fits you</h3><ul class="pz-pf-why">' + fits.map(function (s) { return '<li>' + esc(s) + '</li>'; }).join('') + '</ul>' +
            '<h3 class="pz-pf-h-give">What you give up</h3><p class="pz-pf-give">' + esc(p.giveUp) + '</p></section>' +
            '<section class="pz-pf-card"><h3>How it scores on what you care about</h3>' + bars(p, answers) + '<p class="pz-pf-small">My ratings out of 5, compared with the other pianos I recommend.</p></section>' +
            '</div>' +
            (rec.alts.length ? '<section class="pz-pf-alts" aria-label="Other good choices"><h3 class="pz-pf-h">Also worth a look</h3><div class="pz-pf-alt-grid">' +
                rec.alts.map(function (x) {
                    var q = x.p;
                    return '<article class="pz-pf-alt"><p class="pz-pf-tag">' + esc(x.label) + '</p>' + pic(q, 'pz-pf-alt-img') +
                        '<h4>' + esc(q.name) + '</h4><p class="pz-pf-price">' + esc(q.price) + '</p>' +
                        '<p class="pz-pf-alt-note">' + esc(q.note) + '</p>' +
                        '<div class="pz-pf-ctas">' + btn(q, 'pz-btn-buy pz-btn-sm', 'alt') + '<a class="pz-pf-link" href="' + esc(q.review) + '" data-pf-review="' + esc(q.id) + '">Review →</a></div></article>';
                }).join('') + '</div></section>' : '') +
            '<div class="pz-pf-extra">' +
            '<section class="pz-pf-receipt"><h3>Your setup cost</h3><p class="pz-pf-small">' + esc(setup.text) + '</p><ul class="pz-pf-acc">' +
            '<li><span>' + esc(p.name) + '</span><b>' + (p.min === p.max ? money(p.min) : money(p.min) + '–' + money(p.max)) + '</b></li>' +
            setup.items.map(function (x) { return '<li><a href="' + x.url + '" target="_blank" rel="nofollow noopener">' + esc(x.name) + '</a><b>' + money(x.lo) + '–' + money(x.hi) + '</b></li>'; }).join('') +
            '</ul><p class="pz-pf-total"><span>About</span><b>' + money(p.min + accLo) + '–' + money(p.max + accHi) + '</b></p><p class="pz-pf-small">Accessory prices are typical US prices.</p></section>' +
            '<div class="pz-pf-side">' +
            (learn ? '<section class="pz-pf-card pz-pf-learn"><h3>Learn with it</h3><p><a href="' + learn.url + '"><b>' + esc(learn.name) + '</b></a>: ' + esc(learn.why) + '.' + esc(connect) + '</p>' +
                (answers.learn === 'teacher' ? '<p>Looking for lessons? See the <a href="/best-piano-lessons-online/">online piano lessons I recommend</a>.</p>' : '') +
                (answers.learn === 'self' ? '<p>My guide: <a href="/teach-yourself-piano/">how to teach yourself piano</a>.</p>' : '') + '</section>' : '') +
            (nots.length ? '<section class="pz-pf-card"><h3>Why not…?</h3><ul class="pz-pf-not">' + nots.map(function (n) {
                return '<li><b>' + esc(n.p.name) + ':</b> ' + esc(n.r.charAt(0).toUpperCase() + n.r.slice(1)) + '.</li>';
            }).join('') + '</ul></section>' : '') +
            '</div></div>' +
            '<section class="pz-pf-share" aria-label="Share your result"><div><h3>Share your match</h3><p class="pz-pf-small">Send it to whoever you\'re buying with, or save it for later.</p></div>' +
            '<div class="pz-pf-share-btns">' +
            '<button type="button" class="pz-pf-sbtn" data-share="copy">' + sIco('copy') + 'Copy link</button>' +
            (navigator.share ? '<button type="button" class="pz-pf-sbtn" data-share="native">' + sIco('native') + 'Share</button>' : '') +
            '<a class="pz-pf-sbtn" data-share="whatsapp" target="_blank" rel="noopener" href="https://wa.me/?text=' + encodeURIComponent('My Piano Finder match: ' + p.name + ' ' + shareUrl()) + '">' + sIco('whatsapp') + 'WhatsApp</a>' +
            '<a class="pz-pf-sbtn" data-share="facebook" target="_blank" rel="noopener" href="https://www.facebook.com/sharer/sharer.php?u=' + encodeURIComponent(shareUrl()) + '">' + sIco('facebook') + 'Facebook</a>' +
            '<a class="pz-pf-sbtn" data-share="x" target="_blank" rel="noopener" href="https://x.com/intent/post?text=' + encodeURIComponent('My Piano Finder match: ' + p.name) + '&url=' + encodeURIComponent(shareUrl()) + '">' + sIco('x') + 'X</a>' +
            '<a class="pz-pf-sbtn" data-share="email" href="mailto:?subject=' + encodeURIComponent('Which piano to buy: ' + p.name) + '&body=' + encodeURIComponent('The Piano Finder on Pianoers.com picked the ' + p.name + ' for me:\n' + shareUrl()) + '">' + sIco('email') + 'Email</a>' +
            '</div><p class="pz-pf-copied" role="status" aria-live="polite"></p></section>' +
            '<section class="pz-pf-answers"><h3 class="pz-pf-h">Your answers <span>Tap one to change it</span></h3>' + summary() + '</section>' +
            '<div class="pz-pf-foot"><button type="button" class="pz-pf-back" data-restart>↺ Start again</button>' +
            '<p class="pz-pf-disc">Amazon links are affiliate links. They never change what the finder recommends. Prices are list prices and typical street prices; check the current deal.</p></div>' +
            '</div>';
        root.innerHTML = html;
        try { history.replaceState(null, '', '?pf=' + encode(answers) + location.hash); } catch (e) { /* ignore */ }
        noindexResults();
        if (fromQuiz) {
            var h = root.querySelector('#pz-pf-best-h');
            root.scrollIntoView({ behavior: reduced ? 'auto' : 'smooth', block: 'start' });
            if (h) h.focus({ preventScroll: true });
            play([NOTES[0], NOTES[2], NOTES[4], NOTES[0] * 2], 0.09);
            track('complete', { pf_result: p.id, pf_answers: encode(answers) });
        } else track('shared_view', { pf_result: p.id });
        wireResults(p);
    }
    function wireResults(p) {
        root.querySelectorAll('[data-step]').forEach(function (b) {
            b.addEventListener('click', function () { step = +b.getAttribute('data-step'); lastStep = step; returnToResults = true; renderStep(); root.scrollIntoView({ block: 'start' }); });
        });
        root.querySelectorAll('[data-pf-click]').forEach(function (a) {
            a.addEventListener('click', function () { track('buy_click', { pf_piano: a.getAttribute('data-pf-click'), pf_where: a.getAttribute('data-pf-where') }); });
        });
        root.querySelectorAll('[data-pf-review]').forEach(function (a) {
            a.addEventListener('click', function () { track('review_click', { pf_piano: a.getAttribute('data-pf-review') }); });
        });
        var msg = root.querySelector('.pz-pf-copied');
        root.querySelectorAll('[data-share]').forEach(function (b) {
            b.addEventListener('click', function (e) {
                var how = b.getAttribute('data-share');
                track('share', { pf_channel: how, pf_result: p.id });
                if (how === 'copy') {
                    e.preventDefault();
                    var url = shareUrl();
                    (navigator.clipboard ? navigator.clipboard.writeText(url) : Promise.reject())
                        .then(function () { msg.textContent = 'Link copied.'; }, function () { msg.textContent = url; });
                } else if (how === 'native') {
                    e.preventDefault();
                    navigator.share({ title: 'My Piano Finder match: ' + p.name, url: shareUrl() }).catch(function () { /* cancelled */ });
                }
            });
        });
        root.querySelectorAll('[data-restart]').forEach(function (rs) {
            rs.addEventListener('click', function () {
                answers = {}; step = 0; lastStep = -1; returnToResults = false; track('restart');
                try { history.replaceState(null, '', location.pathname + location.hash); } catch (e) { /* ignore */ }
                renderStep(); root.scrollIntoView({ block: 'start' });
            });
        });
    }

    /* ---------- Start ---------- */
    var shared = decode(new URLSearchParams(location.search).get('pf'));
    if (shared) { answers = shared; started = true; showResults(false); }
    else renderStep();

    /* Test hook: lets the automated tests run every answer combination. */
    window.__pianoFinder = { recommend: recommend, steps: STEPS, pianos: PIANOS, whyFits: whyFits, whyNot: whyNot };
})();
