/* Piano Finder. Loaded by main.js only on pages with <div data-piano-finder>.
   Catalog: src/finder/pianos.json (bundled into assets/js/finder.js by build.sh). */
import catalog from './pianos.json';

(function () {
    'use strict';
    var root = document.querySelector('[data-piano-finder]');
    if (!root || root.getAttribute('data-ready')) return;
    root.setAttribute('data-ready', '1');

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

    /* ---------- Render: questions ---------- */
    function renderStep() {
        var st = STEPS[step];
        var sel = answers[st.key];
        var html = '<div class="pz-pf-step">' +
            '<div class="pz-pf-progress" aria-hidden="true"><span style="width:' + Math.round((step + 1) / STEPS.length * 100) + '%"></span></div>' +
            '<p class="pz-pf-count">Question ' + (step + 1) + ' of ' + STEPS.length + '</p>' +
            '<h2 class="pz-pf-q" tabindex="-1">' + esc(st.q) + '</h2>' +
            (st.hint ? '<p class="pz-pf-hint">' + esc(st.hint) + '</p>' : '') +
            '<div class="pz-pf-opts' + (st.opts.length > 4 ? ' is-grid' : '') + '" role="group" aria-label="' + esc(st.q) + '">' +
            st.opts.map(function (o) {
                var on = st.multi ? (sel || []).indexOf(o[0]) >= 0 : sel === o[0];
                return '<button type="button" class="pz-pf-opt' + (on ? ' is-on' : '') + '" data-v="' + o[0] + '" aria-pressed="' + on + '">' +
                    '<b>' + esc(o[1]) + '</b>' + (o[2] ? '<small>' + esc(o[2]) + '</small>' : '') + '</button>';
            }).join('') + '</div>' +
            '<div class="pz-pf-nav">' +
            (step > 0 ? '<button type="button" class="pz-pf-back">‹ Back</button>' : '<span></span>') +
            (st.multi ? '<button type="button" class="pz-btn pz-btn-buy pz-pf-next"' + ((sel || []).length ? '' : ' disabled') + '>Next ›</button>' : '') +
            '</div></div>';
        root.innerHTML = html;
        var h = root.querySelector('.pz-pf-q');
        if (started) h.focus({ preventScroll: true });
        root.querySelectorAll('.pz-pf-opt').forEach(function (b) {
            b.addEventListener('click', function () { choose(st, b.getAttribute('data-v')); });
        });
        var back = root.querySelector('.pz-pf-back');
        if (back) back.addEventListener('click', function () { step--; renderStep(); });
        var next = root.querySelector('.pz-pf-next');
        if (next) next.addEventListener('click', advance);
    }
    var started = false;
    function choose(st, v) {
        if (!started) { started = true; track('start'); }
        if (st.multi) {
            var cur = (answers[st.key] || []).slice(), i = cur.indexOf(v);
            if (i >= 0) cur.splice(i, 1); else { cur.push(v); if (cur.length > st.multi) cur.shift(); }
            answers[st.key] = cur;
            track('answer', { pf_step: st.key, pf_value: cur.join('-') });
            renderStep();
            return;
        }
        answers[st.key] = v;
        track('answer', { pf_step: st.key, pf_value: v });
        advance();
    }
    function advance() {
        if (returnToResults || step >= STEPS.length - 1) { returnToResults = false; showResults(true); return; }
        step++; renderStep();
    }

    /* ---------- Render: results ---------- */
    function btn(p, cls, where) {
        var amazon = isAmazon(p.buy);
        return '<a class="pz-btn ' + cls + '" href="' + esc(p.buy) + '" target="_blank" rel="' + (amazon ? 'sponsored nofollow noopener' : 'nofollow noopener') + '" data-pf-click="' + esc(p.id) + '" data-pf-where="' + where + '">' + esc(buyLabel(p)) + '</a>';
    }
    function pic(p, cls) {
        if (p.img) return '<img class="' + cls + '" src="' + esc(p.img) + '" alt="' + esc(p.name) + '" loading="lazy" width="600" height="400">';
        return '<div class="' + cls + ' pz-pf-noimg" aria-hidden="true"><span>' + esc(p.brand) + '</span></div>';
    }
    function summary() {
        return '<ul class="pz-pf-chips">' + STEPS.map(function (st, i) {
            var v = answers[st.key];
            var lab = st.multi ? v.map(function (x) { return st.opts.filter(function (o) { return o[0] === x; })[0][1]; }).join(' + ')
                : st.opts.filter(function (o) { return o[0] === v; })[0][1];
            return '<li><button type="button" data-step="' + i + '" aria-label="Change: ' + esc(st.q) + ' (' + esc(lab) + ')">' + esc(lab) + ' <span aria-hidden="true">✎</span></button></li>';
        }).join('') + '</ul>';
    }
    function showResults(fromQuiz) {
        var rec = recommend(answers), p = rec.best;
        var fits = whyFits(p, answers), nots = whyNot(rec, answers), setup = setupCost(p, answers);
        var accLo = 0, accHi = 0;
        setup.items.forEach(function (x) { accLo += x.lo; accHi += x.hi; });
        var learn = answers.learn === 'app' && answers.who === 'child' ? LEARN.appKid : LEARN[answers.learn];
        var connect = answers.learn === 'app'
            ? (p.bt === 'midi' || p.bt === 'both' ? ' It connects to the ' + p.name + ' over Bluetooth.' : ' Connect it to the ' + p.name + ' with a USB cable.')
            : '';
        var html =
            '<div class="pz-pf-results">' +
            '<div class="pz-pf-rhead"><p class="pz-pf-count">Your answers</p>' + summary() + '</div>' +
            (rec.note ? '<p class="pz-pf-note">' + esc(rec.note) + '</p>' : '') +
            '<section class="pz-pf-best" aria-labelledby="pz-pf-best-h">' +
            '<p class="pz-pf-kicker">Your best match</p>' +
            '<div class="pz-pf-best-grid">' + pic(p, 'pz-pf-img') +
            '<div><h2 id="pz-pf-best-h" tabindex="-1">' + esc(p.name) + '</h2>' +
            '<p class="pz-pf-price">' + esc(p.price) + '</p>' +
            '<p class="pz-pf-sub">Why it fits you</p><ul class="pz-pf-why">' + fits.map(function (s) { return '<li>' + esc(s) + '</li>'; }).join('') + '</ul>' +
            '<p class="pz-pf-sub">What you give up</p><p class="pz-pf-give">' + esc(p.giveUp) + '</p>' +
            (p.quote ? '<blockquote class="pz-pf-quote"><p>“' + esc(p.note) + '”</p><cite>Katarina, piano teacher since 2001</cite></blockquote>'
                : '<p class="pz-pf-take"><b>My take:</b> ' + esc(p.note) + '</p>') +
            '<div class="pz-pf-ctas">' + btn(p, 'pz-btn-buy', 'best') + '<a class="pz-btn pz-btn-ghost" href="' + esc(p.review) + '" data-pf-review="' + esc(p.id) + '">Read my review</a></div>' +
            '</div></div></section>' +
            (rec.alts.length ? '<section class="pz-pf-alts" aria-label="Other good choices"><h3>Also worth a look</h3><div class="pz-pf-alt-grid">' +
                rec.alts.map(function (x) {
                    var q = x.p;
                    return '<article class="pz-pf-alt">' + pic(q, 'pz-pf-alt-img') +
                        '<p class="pz-pf-tag">' + esc(x.label) + '</p><h4>' + esc(q.name) + '</h4><p class="pz-pf-price">' + esc(q.price) + '</p>' +
                        '<p>' + esc(q.note) + '</p>' +
                        '<div class="pz-pf-ctas">' + btn(q, 'pz-btn-buy pz-btn-sm', 'alt') + '<a class="pz-pf-link" href="' + esc(q.review) + '" data-pf-review="' + esc(q.id) + '">Review ›</a></div></article>';
                }).join('') + '</div></section>' : '') +
            '<div class="pz-pf-extra">' +
            '<section class="pz-pf-box"><h3>Your setup cost</h3><p>' + esc(setup.text) + '</p><ul class="pz-pf-acc">' +
            '<li><span>' + esc(p.name) + '</span><b>' + (p.min === p.max ? money(p.min) : money(p.min) + '–' + money(p.max)) + '</b></li>' +
            setup.items.map(function (x) { return '<li><a href="' + x.url + '" target="_blank" rel="nofollow noopener">' + esc(x.name) + '</a><b>' + money(x.lo) + '–' + money(x.hi) + '</b></li>'; }).join('') +
            '</ul><p class="pz-pf-total">About <b>' + money(p.min + accLo) + '–' + money(p.max + accHi) + '</b> in total. Accessory prices are typical US prices.</p></section>' +
            (learn ? '<section class="pz-pf-box"><h3>Learn with it</h3><p><a href="' + learn.url + '"><b>' + esc(learn.name) + '</b></a>: ' + esc(learn.why) + '.' + esc(connect) + '</p>' +
                (answers.learn === 'teacher' ? '<p>Looking for lessons? See the <a href="/best-piano-lessons-online/">online piano lessons I recommend</a>.</p>' : '') +
                (answers.learn === 'self' ? '<p>My guide: <a href="/teach-yourself-piano/">how to teach yourself piano</a>.</p>' : '') + '</section>' : '') +
            (nots.length ? '<section class="pz-pf-box"><h3>Why not…?</h3><ul class="pz-pf-not">' + nots.map(function (n) {
                return '<li><b>' + esc(n.p.name) + ':</b> ' + esc(n.r.charAt(0).toUpperCase() + n.r.slice(1)) + '.</li>';
            }).join('') + '</ul></section>' : '') +
            '</div>' +
            '<section class="pz-pf-share" aria-label="Share your result"><h3>Share or save your result</h3>' +
            '<div class="pz-pf-share-btns">' +
            '<button type="button" class="pz-btn pz-btn-ghost pz-btn-sm" data-share="copy">Copy link</button>' +
            (navigator.share ? '<button type="button" class="pz-btn pz-btn-ghost pz-btn-sm" data-share="native">Share…</button>' : '') +
            '<a class="pz-btn pz-btn-ghost pz-btn-sm" data-share="whatsapp" target="_blank" rel="noopener" href="https://wa.me/?text=' + encodeURIComponent('My Piano Finder match: ' + p.name + ' ' + shareUrl()) + '">WhatsApp</a>' +
            '<a class="pz-btn pz-btn-ghost pz-btn-sm" data-share="facebook" target="_blank" rel="noopener" href="https://www.facebook.com/sharer/sharer.php?u=' + encodeURIComponent(shareUrl()) + '">Facebook</a>' +
            '<a class="pz-btn pz-btn-ghost pz-btn-sm" data-share="x" target="_blank" rel="noopener" href="https://x.com/intent/post?text=' + encodeURIComponent('My Piano Finder match: ' + p.name) + '&url=' + encodeURIComponent(shareUrl()) + '">X</a>' +
            '<a class="pz-btn pz-btn-ghost pz-btn-sm" data-share="email" href="mailto:?subject=' + encodeURIComponent('Which piano to buy: ' + p.name) + '&body=' + encodeURIComponent('The Piano Finder on Pianoers.com picked the ' + p.name + ' for me:\n' + shareUrl()) + '">Email it</a>' +
            '</div><p class="pz-pf-copied" role="status" aria-live="polite"></p></section>' +
            '<p class="pz-pf-disc">Amazon links are affiliate links. They never change what the finder recommends. Prices are list prices and typical street prices; check the current deal.</p>' +
            '<p class="pz-pf-restart"><button type="button" class="pz-pf-back" data-restart>↺ Start again</button></p>' +
            '</div>';
        root.innerHTML = html;
        try { history.replaceState(null, '', '?pf=' + encode(answers) + location.hash); } catch (e) { /* ignore */ }
        if (fromQuiz) {
            var h = root.querySelector('#pz-pf-best-h');
            root.scrollIntoView({ behavior: 'smooth', block: 'start' });
            if (h) h.focus({ preventScroll: true });
            track('complete', { pf_result: p.id, pf_answers: encode(answers) });
        } else track('shared_view', { pf_result: p.id });
        wireResults(p);
    }
    function wireResults(p) {
        root.querySelectorAll('[data-step]').forEach(function (b) {
            b.addEventListener('click', function () { step = +b.getAttribute('data-step'); returnToResults = true; renderStep(); root.scrollIntoView({ block: 'start' }); });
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
        var rs = root.querySelector('[data-restart]');
        if (rs) rs.addEventListener('click', function () {
            answers = {}; step = 0; returnToResults = false; track('restart');
            try { history.replaceState(null, '', location.pathname + location.hash); } catch (e) { /* ignore */ }
            renderStep(); root.scrollIntoView({ block: 'start' });
        });
    }

    /* ---------- Start ---------- */
    var shared = decode(new URLSearchParams(location.search).get('pf'));
    if (shared) { answers = shared; started = true; showResults(false); }
    else renderStep();

    /* Test hook: lets the automated tests run every answer combination. */
    window.__pianoFinder = { recommend: recommend, steps: STEPS, pianos: PIANOS, whyFits: whyFits, whyNot: whyNot };
})();
