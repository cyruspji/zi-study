/* Zi · Listening — 博雅汉语听说 · 初级起步篇 I
   Word list lesson by lesson, audio and flashcards.
   Vanilla JS add-on. Routes live under #/listening. Data comes from window.ZI_LISTEN_DATA. */
(function () {
  "use strict";
  var D = window.ZI_LISTEN_DATA;
  if (!D) return;

  var K_PROG = "zi-listen-progress-v1";
  var K_PREF = "zi-listen-prefs-v1";
  var PREFIX = "/listening";

  var root, body, prog, pref, keyHandler = null, st = null;

  /* ------------------------------------------------------------------ helpers */
  function esc(s) {
    return String(s == null ? "" : s).replace(/[&<>"]/g, function (c) {
      return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c];
    });
  }
  function $(sel, r) { return (r || document).querySelector(sel); }
  function read(key, fallback) {
    try { var v = window.localStorage.getItem(key); return v ? JSON.parse(v) : fallback; }
    catch (e) { return fallback; }
  }
  function write(key, val) {
    try { window.localStorage.setItem(key, JSON.stringify(val)); } catch (e) {}
  }
  function shuffle(a) {
    var r = a.slice();
    for (var i = r.length - 1; i > 0; i--) { var j = Math.floor(Math.random() * (i + 1)); var t = r[i]; r[i] = r[j]; r[j] = t; }
    return r;
  }
  function plain(s) {
    return String(s == null ? "" : s).toLowerCase()
      .replace(/\u00fc/g, "v").replace(/u\u0308/g, "v")
      .normalize("NFD").replace(/[\u0300-\u036f]/g, "");
  }
  function go(path) { location.hash = "#" + path; }
  function toast(msg) {
    var t = document.createElement("div");
    t.className = "zs-toast";
    t.textContent = msg;
    document.body.appendChild(t);
    window.setTimeout(function () { t.remove(); }, 2200);
  }
  var ICON = '<svg viewBox="0 0 24 24" width="16" height="16" aria-hidden="true" style="flex:none"><path d="M4 9.5v5h3.6L13 18.5v-13L7.6 9.5H4z" fill="currentColor"/><path d="M16.2 9a4.4 4.4 0 0 1 0 6" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round"/><path d="M18.8 6.6a8 8 0 0 1 0 10.8" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round"/></svg>';

  /* -------------------------------------------------------------------- audio */
  function zhVoice() {
    var vs = (window.speechSynthesis && window.speechSynthesis.getVoices()) || [];
    for (var i = 0; i < vs.length; i++) { if (/^zh/i.test(vs[i].lang)) return vs[i]; }
    return null;
  }
  function speak(text, rate, done) {
    try {
      if (!window.speechSynthesis) { toast("This browser cannot play speech."); return false; }
      window.speechSynthesis.cancel();
      var u = new SpeechSynthesisUtterance(text);
      u.lang = "zh-CN";
      u.rate = rate || 0.85;
      u.pitch = 1;
      var v = zhVoice();
      if (v) u.voice = v;
      if (done) u.onend = done;
      window.speechSynthesis.speak(u);
      return true;
    } catch (e) { return false; }
  }
  function stopSpeech() { try { if (window.speechSynthesis) window.speechSynthesis.cancel(); } catch (e) {} }
  function rate() { return pref.slow ? 0.6 : 0.85; }

  /* --------------------------------------------------------------------- data */
  var LESSONS = {};
  var BY_LESSON = {};
  var CARDS = [];
  var SEARCH = [];

  D.lessons.forEach(function (L) {
    LESSONS[L.n] = L;
    var list = [];
    L.words.forEach(function (w) {
      var c = { n: L.n, h: w.h, p: w.p, e: w.e, kind: "word" };
      list.push(c); CARDS.push(c); SEARCH.push(c);
    });
    (L.proper || []).forEach(function (w) {
      var c = { n: L.n, h: w.h, p: w.p, e: w.e, kind: "proper" };
      list.push(c); CARDS.push(c); SEARCH.push(c);
    });
    BY_LESSON[L.n] = list;
  });

  /* ---------------------------------------------------------------- progress */
  prog = read(K_PROG, { known: {}, last: 0 });
  pref = read(K_PREF, { slow: false, shuffle: false, filter: "all" });

  function keyOf(c) { return c.n + "|" + c.h; }
  function isKnown(c) { return !!prog.known[keyOf(c)]; }
  function setKnown(c, val) {
    if (val) prog.known[keyOf(c)] = 1; else delete prog.known[keyOf(c)];
    prog.last = c.n;
    write(K_PROG, prog);
  }
  function countKnown(list) {
    var k = 0;
    list.forEach(function (c) { if (isKnown(c)) k++; });
    return k;
  }

  /* -------------------------------------------------------------------- root */
  function mount() {
    root = document.createElement("div");
    root.className = "zs";
    root.id = "zi-listen";
    root.hidden = true;
    root.innerHTML =
      '<div class="zs__bar">' +
        '<button class="zs-btn zs-btn--ghost" data-act="exit" aria-label="Leave the Listening book">✕</button>' +
        '<span class="zs__brand">Listening<small>' + esc(D.book.title) + '</small></span>' +
        '<span class="zs__spacer"></span>' +
        '<button class="zs-btn zs-btn--sm" data-act="menu">Menu</button>' +
      '</div>' +
      '<div class="zs__body" id="zl-body"></div>';
    document.body.appendChild(root);
    body = $("#zl-body", root);
    root.addEventListener("click", function (e) {
      var say = e.target.closest ? e.target.closest("[data-say]") : null;
      if (say) {
        speak(say.getAttribute("data-say"), rate());
        return;
      }
      var b = e.target.closest ? e.target.closest("[data-act]") : null;
      if (!b) return;
      var act = b.getAttribute("data-act");
      if (act === "exit") { stopSpeech(); go("/"); return; }
      if (act === "menu") { stopSpeech(); go(PREFIX); return; }
      onAction(e, b, act);
    });
  }

  /* ------------------------------------------------------------------ router */
  var lastHash = null;
  function path() {
    var h = location.hash || "#/";
    var i = h.indexOf("?");
    if (i >= 0) h = h.slice(0, i);
    return h.replace(/^#/, "") || "/";
  }
  function sync() {
    lastHash = location.hash || "#/";
    var p = path();
    if (p === PREFIX || p.indexOf(PREFIX + "/") === 0) {
      root.hidden = false;
      document.documentElement.style.overflow = "hidden";
      render(p);
    } else if (!root.hidden) {
      stopSpeech();
      cleanup();
      root.hidden = true;
      document.documentElement.style.overflow = "";
    }
  }
  function cleanup() {
    if (keyHandler) { window.removeEventListener("keydown", keyHandler); keyHandler = null; }
    st = null;
  }
  function render(p) {
    cleanup();
    var seg = p.split("/");
    var view = seg[2] || "";
    var arg = seg[3] || "";
    root.scrollTop = 0;
    if (view === "lesson") { renderLesson(arg); return; }
    if (view === "cards") { startCards(arg); return; }
    if (view === "search") { renderSearch(arg); return; }
    renderHome();
  }

  /* -------------------------------------------------------------------- home */
  function renderHome() {
    var total = CARDS.length, known = countKnown(CARDS);
    var html =
      '<p class="zs-eyebrow">Listening · ' + esc(D.book.en) + '</p>' +
      '<h1>' + esc(D.book.title) + '</h1>' +
      '<p class="zs-lede">' + esc(D.book.pinyin) + '</p>' +
      '<p class="zs-meta">' + D.stats.lessons + ' lessons · ' + D.stats.words + ' words · ' +
        D.stats.proper + ' proper nouns</p>' +
      '<div class="zs-progress" title="' + known + ' of ' + total + ' known"><i style="width:' +
        (total ? Math.round(known * 100 / total) : 0) + '%"></i></div>' +
      '<p class="zs-hint">' + known + ' of ' + total + ' cards marked as known.' +
        (known ? ' <button class="zs-link" data-act="resetprog">Reset progress</button>' : '') + '</p>' +
      '<div class="zs-row">' +
        '<a class="zs-btn zs-btn--primary" href="#' + PREFIX + '/cards/all">Flashcards · all lessons</a>' +
        (prog.last ? '<a class="zs-btn" href="#' + PREFIX + '/cards/' + prog.last + '">Continue lesson ' + prog.last + '</a>' : '') +
      '</div>' +
      '<div class="zs-search">' +
        '<input class="zs-input" id="zs-q" type="search" placeholder="Search 汉字, pinyin or English" ' +
          'autocomplete="off" enterkeyhint="search" />' +
      '</div>' +
      '<h2 class="zs-h2">Lessons</h2>' +
      '<div class="zs-grid">';

    D.lessons.forEach(function (L) {
      var list = BY_LESSON[L.n];
      var k = countKnown(list);
      var pct = list.length ? Math.round(k * 100 / list.length) : 0;
      html +=
        '<a class="zs-card zs-card--link" href="#' + PREFIX + '/lesson/' + L.n + '">' +
          '<span class="zs-card__no">第 ' + L.n + ' 课</span>' +
          '<h3>' + esc(L.title) + '</h3>' +
          '<p class="zs-card__py">' + esc(L.titlePinyin) + '</p>' +
          '<span class="zs-card__meta">' + list.length + ' cards' +
            ((L.proper || []).length ? ' · ' + L.proper.length + ' proper' : '') + '</span>' +
          '<span class="zs-card__bar"><i style="width:' + pct + '%"></i></span>' +
        '</a>';
    });

    html += '</div>';
    body.innerHTML = html;

    var q = $("#zs-q", body);
    if (q) {
      q.addEventListener("input", function () {
        var v = q.value.trim();
        if (v.length >= 1) renderSearch(v);
        else renderHome();
      });
    }
  }

  /* ------------------------------------------------------------------ search */
  function renderSearch(query) {
    var q = String(query || "").toLowerCase().trim();
    var qp = plain(q);
    var hits = SEARCH.filter(function (w) {
      if (!q) return false;
      return w.h.indexOf(q) >= 0 || plain(w.p).indexOf(qp) >= 0 || w.e.toLowerCase().indexOf(q) >= 0;
    }).slice(0, 60);

    var html =
      '<p class="zs-eyebrow">Search</p>' +
      '<div class="zs-search">' +
        '<input class="zs-input" id="zs-q2" type="search" placeholder="Search 汉字, pinyin or English" ' +
          'autocomplete="off" value="' + esc(query || "") + '" />' +
      '</div>' +
      '<p class="zs-hint">' + (hits.length ? hits.length + ' matching entries' : 'No match in this book.') + '</p>';

    if (hits.length) {
      html += '<div class="zs-list">';
      hits.forEach(function (w) {
        html +=
          '<div class="zs-hit">' +
            '<button class="zs-saybtn" data-say="' + esc(w.h) + '" aria-label="Play ' + esc(w.h) + '">' + esc(w.h) + '</button>' +
            '<span class="zs-hit__body"><b>' + esc(w.p) + '</b>' + esc(w.e) + '</span>' +
            '<a class="zs-hit__lesson" href="#' + PREFIX + '/lesson/' + w.n + '">L' + w.n + '</a>' +
          '</div>';
      });
      html += '</div>';
    }
    html += '<div class="zs-row"><a class="zs-btn" href="#' + PREFIX + '">Back to the book</a></div>';
    body.innerHTML = html;

    var box = $("#zs-q2", body);
    if (box) {
      box.addEventListener("input", function () {
        var v = box.value.trim();
        if (v) { renderSearch(v); var again = $("#zs-q2", body); if (again) { again.focus(); again.setSelectionRange(again.value.length, again.value.length); } }
        else renderHome();
      });
    }
  }

  /* ------------------------------------------------------------------ lesson */
  function wordCard(w) {
    return '<article class="zs-word' + (w.kind === "proper" ? " zs-word--proper" : "") + '">' +
      '<div class="zs-word__head">' +
        '<button class="zs-saybtn zs-saybtn--big" data-say="' + esc(w.h) + '" aria-label="Play ' + esc(w.h) + '">' + esc(w.h) + '</button>' +
        '<div class="zs-word__txt">' +
          '<span class="zs-word__py">' + esc(w.p) + '</span>' +
          '<span class="zs-word__en">' + esc(w.e) + '</span>' +
        '</div>' +
      '</div>' +
    '</article>';
  }

  function renderLesson(n) {
    var L = LESSONS[n];
    if (!L || !L.words) { go(PREFIX); return; }
    var list = BY_LESSON[n];
    var known = countKnown(list);
    var html =
      '<p class="zs-eyebrow"><a href="#' + PREFIX + '">Listening</a> · 第 ' + L.n + ' 课</p>' +
      '<h1>' + esc(L.title) + '</h1>' +
      (L.titlePinyin ? '<p class="zs-lede">' + esc(L.titlePinyin) + '</p>' : '') +
      '<p class="zs-meta">' + list.length + ' cards · ' + known + ' known</p>' +
      '<div class="zs-row">' +
        '<a class="zs-btn zs-btn--primary" href="#' + PREFIX + '/cards/' + n + '">Flashcards</a>' +
        '<button class="zs-btn zs-btn--sm" data-act="sayall" data-say="' + esc(list.map(function (c) { return c.h; }).join("，")) + '">Play all</button>' +
      '</div>' +
      '<div class="zs-words">' +
        L.words.map(function (w) { return wordCard({ n: L.n, h: w.h, p: w.p, e: w.e, kind: "word" }); }).join("") +
      '</div>';

    if ((L.proper || []).length) {
      html += '<h2 class="zs-h2">Proper nouns</h2><div class="zs-words">' +
        L.proper.map(function (w) { return wordCard({ n: L.n, h: w.h, p: w.p, e: w.e, kind: "proper" }); }).join("") +
        '</div>';
    }

    html += '<div class="zs-row">' +
      (LESSONS[L.n - 1] ? '<a class="zs-btn zs-btn--sm" href="#' + PREFIX + '/lesson/' + (L.n - 1) + '">← Lesson ' + (L.n - 1) + '</a>' : '') +
      (LESSONS[L.n + 1] ? '<a class="zs-btn zs-btn--sm" href="#' + PREFIX + '/lesson/' + (L.n + 1) + '">Lesson ' + (L.n + 1) + ' →</a>' : '') +
      '<a class="zs-btn zs-btn--sm" href="#' + PREFIX + '">All lessons</a></div>';

    body.innerHTML = html;
  }

  /* ------------------------------------------------------------------- cards */
  function deck(arg) {
    var list = arg === "all" ? CARDS.slice() : (BY_LESSON[arg] || []).slice();
    if (pref.filter === "learning") list = list.filter(function (c) { return !isKnown(c); });
    if (pref.shuffle) list = shuffle(list);
    return list;
  }
  function deckTitle(arg) {
    if (arg === "all") return "All lessons";
    var L = LESSONS[arg];
    return L ? "第 " + L.n + " 课 · " + L.title : "Flashcards";
  }

  function startCards(arg) {
    var list = deck(arg);
    st = { arg: arg, list: list, i: 0, flipped: false };
    if (!list.length) {
      body.innerHTML =
        '<p class="zs-eyebrow">Flashcards</p>' +
        '<h1>' + esc(deckTitle(arg)) + '</h1>' +
        '<p>Nothing left in this deck — every card is already marked as known.</p>' +
        '<div class="zs-row"><button class="zs-btn zs-btn--primary" data-act="resetfilter">Show all cards</button>' +
        '<a class="zs-btn" href="#' + PREFIX + '">Back to the book</a></div>';
      return;
    }
    drawCard();
  }

  function cardHeader() {
    return '<div class="zs-runhead">' +
      '<a class="zs-runhead__back" href="#' + PREFIX + '/lesson/' + (st.arg === "all" ? (prog.last || D.lessons[0].n) : st.arg) + '">✕</a>' +
      '<span class="zs-runhead__title">' + esc(deckTitle(st.arg)) + '</span>' +
      '<span class="zs-runhead__count">' + (st.i + 1) + ' / ' + st.list.length + '</span>' +
      '</div>';
  }

  function cardTools() {
    return '<div class="zs-tools">' +
      '<button class="zs-toggle' + (pref.shuffle ? ' is-on' : '') + '" data-act="shuffle">Shuffle</button>' +
      '<button class="zs-toggle' + (pref.filter === "learning" ? ' is-on' : '') + '" data-act="filter">' +
        (pref.filter === "learning" ? "Only to learn" : "All cards") + '</button>' +
      '<button class="zs-toggle' + (pref.slow ? ' is-on' : '') + '" data-act="slow">Slow audio</button>' +
      '</div>';
  }

  function drawCard() {
    var c = st.list[st.i];
    var known = isKnown(c);
    body.innerHTML = cardHeader() + cardTools() +
      '<div class="zs-stage">' +
        '<div class="zs-flash' + (st.flipped ? ' is-flipped' : '') + '" id="zs-flash" data-act="flip">' +
          '<div class="zs-flash__face zs-flash__face--front">' +
            '<span class="zs-flash__tag">' + (c.kind === "proper" ? "proper noun · 第 " + c.n + " 课" : "第 " + c.n + " 课") + '</span>' +
            '<span class="zs-flash__zh">' + esc(c.h) + '</span>' +
            '<span class="zs-flash__hint">tap to flip</span>' +
          '</div>' +
          '<div class="zs-flash__face zs-flash__face--back">' +
            '<span class="zs-flash__zh zs-flash__zh--sm">' + esc(c.h) + '</span>' +
            '<span class="zs-flash__py">' + esc(c.p) + '</span>' +
            '<span class="zs-flash__en">' + esc(c.e) + '</span>' +
          '</div>' +
        '</div>' +
      '</div>' +
      '<div class="zs-row zs-row--center">' +
        '<button class="zs-btn zs-btn--ghost" data-act="prev" aria-label="Previous card">←</button>' +
        '<button class="zs-btn" data-say="' + esc(c.h) + '">' + ICON + ' ' + esc(c.h) + '</button>' +
        '<button class="zs-btn zs-btn--ghost" data-act="next" aria-label="Next card">→</button>' +
      '</div>' +
      '<div class="zs-row zs-row--center zs-mark">' +
        '<button class="zs-btn zs-mark__no" data-act="learn">Still learning</button>' +
        '<button class="zs-btn zs-btn--primary zs-mark__yes" data-act="know">I know this' + (known ? ' ✓' : '') + '</button>' +
      '</div>';

    var card = $("#zs-flash", body);
    if (card) swipe(card, function () { st.i = Math.max(0, st.i - 1); st.flipped = false; drawCard(); }, function () { nextCard(); });

    if (keyHandler) { window.removeEventListener("keydown", keyHandler); keyHandler = null; }
    keyHandler = function (e) {
      if (!st) return;
      if (e.key === " " || e.key === "Enter") { e.preventDefault(); st.flipped = !st.flipped; drawCard(); }
      else if (e.key === "ArrowRight") nextCard();
      else if (e.key === "ArrowLeft") { st.i = Math.max(0, st.i - 1); st.flipped = false; drawCard(); }
      else if (e.key.toLowerCase() === "s") speak(st.list[st.i].h, rate());
    };
    window.addEventListener("keydown", keyHandler);
  }

  function nextCard() {
    if (st.i >= st.list.length - 1) { finishCards(); return; }
    st.i++;
    st.flipped = false;
    drawCard();
  }

  function finishCards() {
    var known = countKnown(st.list);
    body.innerHTML = cardHeader() +
      '<div class="zs-done">' +
        '<p class="zs-eyebrow">Deck finished</p>' +
        '<h2>Nice work.</h2>' +
        '<p class="zs-score"><strong>' + known + '</strong><span>of ' + st.list.length + ' cards marked as known</span></p>' +
        '<div class="zs-row"><button class="zs-btn zs-btn--primary" data-act="restart">Go through again</button>' +
        '<a class="zs-btn" href="#' + PREFIX + '/lesson/' + (st.arg === "all" ? (prog.last || D.lessons[0].n) : st.arg) + '">Back to the lesson</a></div>' +
      '</div>';
  }

  function swipe(el, left, right) {
    var x0 = null, y0 = null;
    el.addEventListener("pointerdown", function (e) { x0 = e.clientX; y0 = e.clientY; });
    el.addEventListener("pointerup", function (e) {
      if (x0 == null) return;
      var dx = e.clientX - x0, dy = e.clientY - y0;
      x0 = null;
      if (Math.abs(dx) > 46 && Math.abs(dx) > Math.abs(dy)) { if (dx < 0) right(); else left(); }
    });
    el.addEventListener("pointercancel", function () { x0 = null; });
  }

  /* ------------------------------------------------------------------ actions */
  function onAction(e, b, act) {
    if (act === "resetprog") {
      if (window.confirm("Clear every known mark for this book?")) {
        prog = { known: {}, last: 0 };
        write(K_PROG, prog);
        renderHome();
      }
      return;
    }
    if (act === "flip") { if (st) { st.flipped = !st.flipped; drawCard(); } return; }
    if (act === "resetfilter") { pref.filter = "all"; write(K_PREF, pref); startCards(st ? st.arg : "all"); return; }
    if (act === "sayall") return;                       // handled by the speech branch
    if (!st) return;
    if (act === "prev") { st.i = Math.max(0, st.i - 1); st.flipped = false; drawCard(); }
    else if (act === "next") nextCard();
    else if (act === "say") speak(st.list[st.i].h, rate());
    else if (act === "know") { setKnown(st.list[st.i], true); nextCard(); }
    else if (act === "learn") { setKnown(st.list[st.i], false); nextCard(); }
    else if (act === "shuffle") { pref.shuffle = !pref.shuffle; write(K_PREF, pref); startCards(st.arg); }
    else if (act === "filter") { pref.filter = pref.filter === "learning" ? "all" : "learning"; write(K_PREF, pref); startCards(st.arg); }
    else if (act === "slow") { pref.slow = !pref.slow; write(K_PREF, pref); drawCard(); }
    else if (act === "restart") startCards(st.arg);
  }

  /* --------------------------------------------------------------------- boot */
  function poll() {
    var h = location.hash || "#/";
    if (h !== lastHash) sync();
  }
  function boot() {
    mount();
    window.addEventListener("hashchange", sync);
    window.addEventListener("popstate", poll);
    try {
      ["pushState", "replaceState"].forEach(function (m) {
        var original = window.history[m];
        if (!original) return;
        window.history[m] = function () {
          var out = original.apply(this, arguments);
          window.setTimeout(poll, 0);
          return out;
        };
      });
    } catch (e) {}
    window.setInterval(poll, 250);
    sync();
  }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", boot);
  else boot();
})();
