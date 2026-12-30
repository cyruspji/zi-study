/* Zi · Speaking — 探索汉语 · 入门篇 (Tànsuǒ Hànyǔ · Rùmén Piān)
   Word lists lesson by lesson, flashcards, audio, examples and quizzes.
   Vanilla JS add-on. Routes live under #/speaking. Data comes from window.ZI_SPEAK_DATA. */
(function () {
  "use strict";
  var D = window.ZI_SPEAK_DATA;
  if (!D) return;

  var K_PROG = "zi-speak-progress-v1";
  var K_PREF = "zi-speak-prefs-v1";
  var PREFIX = "/speaking";

  var root, body, prog, pref, padCleanup = null, keyHandler = null;

  /* ------------------------------------------------------------------ helpers */
  function esc(s) {
    return String(s == null ? "" : s).replace(/[&<>"]/g, function (c) {
      return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c];
    });
  }
  function $(sel, r) { return (r || document).querySelector(sel); }
  function $$(sel, r) { return Array.prototype.slice.call((r || document).querySelectorAll(sel)); }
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
  var SPK2 = '<svg viewBox="0 0 24 24" width="30" height="30" aria-hidden="true"><path d="M4 9.5v5h3.6L13 18.5v-13L7.6 9.5H4z" fill="currentColor"/><path d="M16.2 9a4.4 4.4 0 0 1 0 6" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round"/><path d="M18.8 6.6a8 8 0 0 1 0 10.8" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round"/></svg>';
  function toast(msg) {
    var t = document.createElement("div");
    t.className = "zs-toast";
    t.textContent = msg;
    document.body.appendChild(t);
    window.setTimeout(function () { t.remove(); }, 2200);
  }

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

  /* ------------------------------------------------------------------- data */
  var LESSONS = {};          // n -> lesson object
  var CARDS = [];            // head words + proper nouns, in book order
  var BY_LESSON = {};        // n -> cards
  var SEARCH = [];           // every entry, parts included, for the search box

  D.lessons.forEach(function (L) {
    LESSONS[L.n] = L;
    var list = [];
    L.words.forEach(function (w) {
      var c = { n: L.n, h: w.h, p: w.p, e: w.e, ex: w.ex, exP: w.exP, exE: w.exE, kind: "word" };
      list.push(c);
      CARDS.push(c);
      SEARCH.push({ n: L.n, h: w.h, p: w.p, e: w.e, kind: "word" });
      (w.subs || []).forEach(function (s) {
        SEARCH.push({ n: L.n, h: s.h, p: s.p, e: s.e, kind: "part" });
      });
    });
    (L.proper || []).forEach(function (w) {
      var c = { n: L.n, h: w.h, p: w.p, e: w.e, ex: "", exP: "", exE: "", kind: "proper" };
      list.push(c);
      CARDS.push(c);
      SEARCH.push({ n: L.n, h: w.h, p: w.p, e: w.e, kind: "proper" });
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
    root.id = "zi-speak";
    root.hidden = true;
    root.innerHTML =
      '<div class="zs__bar">' +
        '<button class="zs-btn zs-btn--ghost" data-act="exit" aria-label="Leave the Speaking book">✕</button>' +
        '<span class="zs__brand">Speaking<small>探索汉语 · 入门篇</small></span>' +
        '<span class="zs__spacer"></span>' +
        '<button class="zs-btn zs-btn--sm" data-act="menu">Menu</button>' +
      '</div>' +
      '<div class="zs__body" id="zs-body"></div>';
    document.body.appendChild(root);
    body = $("#zs-body", root);
    root.addEventListener("click", function (e) {
      var say = e.target.closest ? e.target.closest("[data-say]") : null;
      if (say) {
        var txt = say.getAttribute("data-say");
        speak(txt, rate());
        return;
      }
      var b = e.target.closest ? e.target.closest("[data-act]") : null;
      if (!b) return;
      var act = b.getAttribute("data-act");
      if (act === "exit") { stopSpeech(); go("/"); }
      else if (act === "menu") { stopSpeech(); go(PREFIX); }
    });
    root.addEventListener("click", onAction);
  }
  function rate() { return pref.slow ? 0.6 : 0.85; }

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
    if (padCleanup) { try { padCleanup(); } catch (e) {} padCleanup = null; }
    if (keyHandler) { window.removeEventListener("keydown", keyHandler); keyHandler = null; }
  }
  function render(p) {
    cleanup();
    var seg = p.split("/");
    var view = seg[2] || "";
    var arg = seg[3] || "";
    root.scrollTop = 0;
    if (view === "lesson") { renderLesson(arg); return; }
    if (view === "cards") { startCards(arg); return; }
    if (view === "quiz") { startQuiz(arg); return; }
    if (view === "search") { renderSearch(arg); return; }
    renderHome();
  }

  /* -------------------------------------------------------------------- home */
  function lessonLabel(L) {
    return L.title ? L.title : (L.topic || "");
  }
  function renderHome() {
    var total = CARDS.length, known = countKnown(CARDS);
    var html =
      '<p class="zs-eyebrow">Speaking · ' + esc(D.book.en) + '</p>' +
      '<h1>' + esc(D.book.title) + '</h1>' +
      '<p class="zs-lede">' + esc(D.book.pinyin) + '</p>' +
      '<p class="zs-meta">' + D.stats.lessons + ' lessons · ' + D.stats.words + ' words · ' +
        D.stats.parts + ' word parts · ' + D.stats.proper + ' proper nouns · ' + D.stats.examples + ' example sentences</p>' +
      '<div class="zs-progress" title="' + known + ' of ' + total + ' known"><i style="width:' +
        (total ? Math.round(known * 100 / total) : 0) + '%"></i></div>' +
      '<p class="zs-hint">' + known + ' of ' + total + ' cards marked as known.' +
        (known ? ' <button class="zs-link" data-act="resetprog">Reset progress</button>' : '') + '</p>' +
      '<div class="zs-row">' +
        '<a class="zs-btn zs-btn--primary" href="#' + PREFIX + '/cards/all">Flashcards · all lessons</a>' +
        '<a class="zs-btn" href="#' + PREFIX + '/quiz/all">Quiz · all lessons</a>' +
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
          '<h3>' + esc(lessonLabel(L)) + '</h3>' +
          '<p class="zs-card__py">' + esc(L.titlePinyin) + '</p>' +
          '<span class="zs-card__meta">' + list.length + ' cards' +
            (L.proper.length ? ' · ' + L.proper.length + ' proper' : '') + '</span>' +
          '<span class="zs-card__bar"><i style="width:' + pct + '%"></i></span>' +
        '</a>';
    });

    html += '</div>';
    body.innerHTML = html;

    var q = $("#zs-q", body);
    if (q) {
      q.addEventListener("input", function () {
        var v = q.value.trim();
        if (v.length >= 1) renderSearch(decodeURIComponent(v), true);
        else renderHome();
      });
    }
  }

  /* ------------------------------------------------------------------ search */
  function renderSearch(query, keepFocus) {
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
        if (v) renderSearch(v, true); else renderHome();
        if (keepFocus) {
          var again = $("#zs-q2", body);
          if (again) { again.focus(); again.setSelectionRange(again.value.length, again.value.length); }
        }
      });
    }
  }

  /* ------------------------------------------------------------------ lesson */
  function renderLesson(n) {
    var L = LESSONS[n];
    if (!L) { go(PREFIX); return; }
    var list = BY_LESSON[n];
    var known = countKnown(list);

    var html =
      '<p class="zs-eyebrow"><a href="#' + PREFIX + '">Speaking</a> · 第 ' + L.n + ' 课</p>' +
      '<h1>' + esc(lessonLabel(L)) + '</h1>' +
      (L.titlePinyin ? '<p class="zs-lede">' + esc(L.titlePinyin) + '</p>' : '') +
      '<p class="zs-meta">' + list.length + ' cards · ' + known + ' known</p>' +
      '<div class="zs-row">' +
        '<a class="zs-btn zs-btn--primary" href="#' + PREFIX + '/cards/' + n + '">Flashcards</a>' +
        '<a class="zs-btn" href="#' + PREFIX + '/quiz/' + n + '">Quiz</a>' +
        '<button class="zs-btn zs-btn--sm" data-act="sayall" data-say="' + esc(list.map(function (c) { return c.h; }).join("，")) + '">Play all</button>' +
      '</div>' +
      '<div class="zs-words">';

    L.words.forEach(function (w) {
      html +=
        '<article class="zs-word">' +
          '<div class="zs-word__head">' +
            '<button class="zs-saybtn zs-saybtn--big" data-say="' + esc(w.h) + '" aria-label="Play ' + esc(w.h) + '">' + esc(w.h) + '</button>' +
            '<div class="zs-word__txt">' +
              '<span class="zs-word__py">' + esc(w.p) + '</span>' +
              '<span class="zs-word__en">' + esc(w.e) + '</span>' +
            '</div>' +
          '</div>' +
          (w.ex ? '<div class="zs-ex">' +
            '<button class="zs-ex__zh" data-say="' + esc(w.ex) + '">' + esc(w.ex) + '</button>' +
            '<span class="zs-ex__py">' + esc(w.exP) + '</span>' +
            '<span class="zs-ex__en">' + esc(w.exE) + '</span>' +
          '</div>' : '') +
          (w.subs && w.subs.length ? '<div class="zs-subs">' + w.subs.map(function (s) {
            return '<button class="zs-sub" data-say="' + esc(s.h) + '">' + esc(s.h) +
              ' <i>' + esc(s.p) + '</i> ' + esc(s.e) + '</button>';
          }).join("") + '</div>' : '') +
        '</article>';
    });

    html += '</div>';

    if (L.proper.length) {
      html += '<h2 class="zs-h2">Proper nouns</h2><div class="zs-words">';
      L.proper.forEach(function (w) {
        html +=
          '<article class="zs-word zs-word--proper">' +
            '<div class="zs-word__head">' +
              '<button class="zs-saybtn zs-saybtn--big" data-say="' + esc(w.h) + '" aria-label="Play ' + esc(w.h) + '">' + esc(w.h) + '</button>' +
              '<div class="zs-word__txt">' +
                '<span class="zs-word__py">' + esc(w.p) + '</span>' +
                '<span class="zs-word__en">' + esc(w.e) + '</span>' +
              '</div>' +
            '</div>' +
          '</article>';
      });
      html += '</div>';
    }

    html += '<div class="zs-row zs-row--end">' +
      (L.n > 1 ? '<a class="zs-btn" href="#' + PREFIX + '/lesson/' + (L.n - 1) + '">← Lesson ' + (L.n - 1) + '</a>' : '') +
      (L.n < D.lessons.length ? '<a class="zs-btn" href="#' + PREFIX + '/lesson/' + (L.n + 1) + '">Lesson ' + (L.n + 1) + ' →</a>' : '') +
      '</div>';

    body.innerHTML = html;
  }

  /* -------------------------------------------------------------- deck picker */
  function deck(arg) {
    var list;
    if (arg === "all" || !arg) list = CARDS.slice();
    else list = (BY_LESSON[Number(arg)] || []).slice();
    if (pref.filter === "learning") list = list.filter(function (c) { return !isKnown(c); });
    if (pref.shuffle) list = shuffle(list);
    return list;
  }
  function deckTitle(arg) {
    if (arg === "all" || !arg) return "All lessons";
    var L = LESSONS[Number(arg)];
    return L ? "Lesson " + L.n + " · " + lessonLabel(L) : "Lesson";
  }

  /* ------------------------------------------------------------------- cards */
  var st = null;   // running flashcard / quiz state

  function startCards(arg) {
    var list = deck(arg);
    st = { mode: "cards", arg: arg, list: list, i: 0, flipped: false, done: 0 };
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
      '<a class="zs-runhead__back" href="#' + PREFIX + '/lesson/' + (st.arg === "all" ? 1 : st.arg) + '">✕</a>' +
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
    var html = cardHeader() + cardTools() +
      '<div class="zs-stage">' +
        '<div class="zs-flash' + (st.flipped ? ' is-flipped' : '') + '" id="zs-flash" data-act="flip">' +
          '<div class="zs-flash__face zs-flash__face--front">' +
            '<span class="zs-flash__tag">' + (c.kind === "proper" ? "proper noun" : "第 " + c.n + " 课") + '</span>' +
            '<span class="zs-flash__zh">' + esc(c.h) + '</span>' +
            '<span class="zs-flash__hint">tap to flip</span>' +
          '</div>' +
          '<div class="zs-flash__face zs-flash__face--back">' +
            '<span class="zs-flash__zh zs-flash__zh--sm">' + esc(c.h) + '</span>' +
            '<span class="zs-flash__py">' + esc(c.p) + '</span>' +
            '<span class="zs-flash__en">' + esc(c.e) + '</span>' +
            (c.ex ? '<span class="zs-flash__ex">' + esc(c.ex) + '</span>' +
              '<span class="zs-flash__expy">' + esc(c.exP) + '</span>' +
              '<span class="zs-flash__exen">' + esc(c.exE) + '</span>' : '') +
          '</div>' +
        '</div>' +
      '</div>' +
      '<div class="zs-row zs-row--center">' +
        '<button class="zs-btn zs-btn--ghost" data-act="prev" aria-label="Previous card">←</button>' +
        '<button class="zs-btn" data-act="say"><svg viewBox="0 0 24 24" width="16" height="16" aria-hidden="true" style="flex:none"><path d="M4 9.5v5h3.6L13 18.5v-13L7.6 9.5H4z" fill="currentColor"/><path d="M16.2 9a4.4 4.4 0 0 1 0 6" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round"/><path d="M18.8 6.6a8 8 0 0 1 0 10.8" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round"/></svg> ' + esc(c.h) + '</button>' +
        (c.ex ? '<button class="zs-btn" data-act="sayex">Example</button>' : '') +
        '<button class="zs-btn zs-btn--ghost" data-act="next" aria-label="Next card">→</button>' +
      '</div>' +
      '<div class="zs-row zs-row--center zs-mark">' +
        '<button class="zs-btn zs-mark__no" data-act="learn">Still learning</button>' +
        '<button class="zs-btn zs-btn--primary zs-mark__yes" data-act="know">I know this' + (known ? ' ✓' : '') + '</button>' +
      '</div>';

    body.innerHTML = html;

    var card = $("#zs-flash", body);
    if (card) swipe(card, function () { st.i = Math.max(0, st.i - 1); st.flipped = false; drawCard(); },
                          function () { nextCard(); });
    if (keyHandler) { window.removeEventListener("keydown", keyHandler); keyHandler = null; }
    keyHandler = function (e) {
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
        '<a class="zs-btn" href="#' + PREFIX + '/lesson/' + (st.arg === "all" ? 1 : st.arg) + '">Back to the lesson</a></div>' +
      '</div>';
  }

  function swipe(el, left, right) {
    var x0 = null, y0 = null;
    function down(e) { x0 = e.clientX; y0 = e.clientY; }
    function up(e) {
      if (x0 == null) return;
      var dx = e.clientX - x0, dy = e.clientY - y0;
      x0 = null;
      if (Math.abs(dx) > 46 && Math.abs(dx) > Math.abs(dy)) { if (dx < 0) right(); else left(); }
    }
    el.addEventListener("pointerdown", down);
    el.addEventListener("pointerup", up);
    el.addEventListener("pointercancel", function () { x0 = null; });
  }

  /* -------------------------------------------------------------------- quiz */
  function startQuiz(arg) {
    var pool = deck(arg);
    if (pool.length < 4) {
      body.innerHTML =
        '<p class="zs-eyebrow">Quiz</p><h1>' + esc(deckTitle(arg)) + '</h1>' +
        '<p>This deck has too few cards for a quiz right now.</p>' +
        '<div class="zs-row"><button class="zs-btn zs-btn--primary" data-act="resetfilter">Show all cards</button>' +
        '<a class="zs-btn" href="#' + PREFIX + '">Back to the book</a></div>';
      return;
    }
    var n = Math.min(10, pool.length);
    var picked = shuffle(pool).slice(0, n);
    st = { mode: "quiz", arg: arg, pool: pool, qs: picked, i: 0, right: 0, wrong: [], answered: false, chosen: -1 };
    drawQuestion();
  }

  function drawQuestion() {
    var c = st.qs[st.i];
    var kinds = ["meaning", "hanzi", "listen"];
    var kind = kinds[st.i % 3];
    var others = shuffle(st.pool.filter(function (x) { return x.h !== c.h; })).slice(0, 3);
    var opts = shuffle([c].concat(others));

    var prompt, head;
    if (kind === "meaning") {
      head = '<p class="zs-prompt">What does this mean?</p>';
      prompt = '<div class="zs-qzh">' + esc(c.h) + '</div>' +
        '<div class="zs-qpy">' + esc(c.p) + '</div>';
    } else if (kind === "hanzi") {
      head = '<p class="zs-prompt">Which characters mean this?</p>';
      prompt = '<div class="zs-qen">' + esc(c.e) + '</div>';
    } else {
      head = '<p class="zs-prompt">Listen, then choose the word you hear.</p>';
      prompt = '<div class="zs-qaudio"><button class="zs-audio" data-act="sayq" aria-label="Play again">' + SPK2 + '</button></div>';
    }

    var html = '<div class="zs-runhead">' +
        '<a class="zs-runhead__back" href="#' + PREFIX + '/lesson/' + (st.arg === "all" ? 1 : st.arg) + '">✕</a>' +
        '<span class="zs-runhead__title">' + esc(deckTitle(st.arg)) + ' · Quiz</span>' +
        '<span class="zs-runhead__count">' + (st.i + 1) + ' / ' + st.qs.length + '</span>' +
      '</div>' + head + prompt + '<div class="zs-options" id="zs-opts">';

    opts.forEach(function (o, idx) {
      var label = kind === "meaning" ? esc(o.e) : esc(o.h);
      var sub = kind === "meaning" ? "" : '<i>' + esc(o.p) + '</i>';
      html += '<button class="zs-opt" data-opt="' + idx + '" data-h="' + esc(o.h) + '">' +
        '<span>' + label + '</span>' + sub + '</button>';
    });
    html += '</div><div id="zs-fb"></div>';

    body.innerHTML = html;
    if (kind === "listen") window.setTimeout(function () { if (st && st.mode === "quiz" && !st.answered) speak(c.h, rate()); }, 260);

    $$(".zs-opt", body).forEach(function (b) {
      b.addEventListener("click", function () { answer(b, c, kind); });
    });
  }

  function answer(btn, c, kind) {
    if (st.answered) return;
    st.answered = true;
    var ok = btn.getAttribute("data-h") === c.h;
    if (ok) st.right++; else st.wrong.push(c);
    $$(".zs-opt", body).forEach(function (b) {
      if (b.getAttribute("data-h") === c.h) b.classList.add("is-right");
      else if (b === btn) b.classList.add("is-wrong");
      b.disabled = true;
    });
    var fb = $("#zs-fb", body);
    if (fb) {
      fb.innerHTML = '<div class="zs-feedback ' + (ok ? "is-right" : "is-wrong") + '">' +
        '<strong>' + (ok ? "Right." : "Not quite — " + esc(c.h)) + '</strong>' +
        '<p class="zs-fbzh">' + esc(c.h) + ' <span>' + esc(c.p) + '</span> — ' + esc(c.e) + '</p>' +
        (c.ex ? '<p class="zs-fbex">' + esc(c.ex) + '</p><p class="zs-fbexen">' + esc(c.exP) + '<br>' + esc(c.exE) + '</p>' : '') +
        '</div>' +
        '<div class="zs-row"><button class="zs-btn zs-btn--primary" data-act="nextq">' +
          (st.i >= st.qs.length - 1 ? "See the score" : "Next question") + '</button></div>';
    }
    speak(c.h, rate());
  }

  function finishQuiz() {
    var total = st.qs.length;
    var html = '<div class="zs-done">' +
      '<p class="zs-eyebrow">Quiz finished</p>' +
      '<p class="zs-score"><strong>' + st.right + '</strong><span>out of ' + total + ' correct</span></p>';
    if (st.wrong.length) {
      html += '<h2 class="zs-h2">Worth another look</h2><div class="zs-wrongs">';
      st.wrong.forEach(function (c) {
        html += '<div class="zs-wrong">' +
          '<button class="zs-saybtn" data-say="' + esc(c.h) + '">' + esc(c.h) + '</button>' +
          '<span><b>' + esc(c.p) + '</b> ' + esc(c.e) +
            (c.ex ? '<em>' + esc(c.ex) + '</em>' : '') + '</span>' +
          '</div>';
      });
      html += '</div>';
    } else {
      html += '<p>Every answer was right.</p>';
    }
    html += '<div class="zs-row">' +
      '<button class="zs-btn zs-btn--primary" data-act="restart">Another round</button>' +
      '<a class="zs-btn" href="#' + PREFIX + '/lesson/' + (st.arg === "all" ? 1 : st.arg) + '">Back to the lesson</a>' +
      '</div></div>';
    body.innerHTML = html;
  }

  /* ------------------------------------------------------------------ actions */
  function onAction(e) {
    var b = e.target.closest ? e.target.closest("[data-act]") : null;
    if (!b) return;
    var act = b.getAttribute("data-act");
    if (act === "resetprog") {
      if (window.confirm("Clear every known mark for this book?")) {
        prog = { known: {}, last: 0 };
        write(K_PROG, prog);
        renderHome();
      }
      return;
    }
    if (act === "flip") { if (st && st.mode === "cards") { st.flipped = !st.flipped; drawCard(); } return; }
    if (act === "sayall") return;                      // handled by the speech branch
    if (!st) {
      if (act === "resetfilter") { pref.filter = "all"; write(K_PREF, pref); go(PREFIX + "/cards/" + (st ? st.arg : "all")); }
      return;
    }
    if (act === "prev") { st.i = Math.max(0, st.i - 1); st.flipped = false; drawCard(); }
    else if (act === "next") { if (st.mode === "cards") nextCard(); }
    else if (act === "say") { if (st.mode === "cards") speak(st.list[st.i].h, rate()); else if (st.mode === "quiz") speak(st.qs[st.i].h, rate()); }
    else if (act === "sayex") { var c = st.list[st.i]; if (c && c.ex) speak(c.ex, rate()); }
    else if (act === "know") { var c2 = st.list[st.i]; setKnown(c2, true); nextCard(); }
    else if (act === "learn") { var c3 = st.list[st.i]; setKnown(c3, false); nextCard(); }
    else if (act === "shuffle") { pref.shuffle = !pref.shuffle; write(K_PREF, pref); startCards(st.arg); }
    else if (act === "filter") { pref.filter = pref.filter === "learning" ? "all" : "learning"; write(K_PREF, pref); startCards(st.arg); }
    else if (act === "slow") { pref.slow = !pref.slow; write(K_PREF, pref); drawCard(); }
    else if (act === "restart") { if (st.mode === "cards") startCards(st.arg); else startQuiz(st.arg); }
    else if (act === "nextq") { st.answered = false; st.i++; if (st.i >= st.qs.length) finishQuiz(); else drawQuestion(); }
    else if (act === "sayq") { speak(st.qs[st.i].h, rate()); }
    else if (act === "resetfilter") { pref.filter = "all"; write(K_PREF, pref); if (st.mode === "cards") startCards(st.arg); else startQuiz(st.arg); }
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
