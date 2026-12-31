/* Zi · Exam Lab — handwriting dictation, error hunting, sentence building, mock exams, stories.
   Vanilla JS add-on. Routes live under #/exam. Data comes from window.ZI_LAB_DATA. */
(function () {
  "use strict";
  var D = window.ZI_LAB_DATA;
  if (!D) return;

  var APP_ROUTES = { "/": 1, "/study": 1, "/write": 1, "/words": 1, "/tones": 1, "/dictation": 1, "/grammar": 1, "/dictionary": 1, "/radicals": 1, "/quiz": 1 };
  var HANZI = /^[\u4e00-\u9fff]+$/;
  var K_EXAM = "zi-lab-exams", K_DICT = "zi-lab-dictation";
  var RATES = [0.4, 0.5, 0.65, 0.8, 1];
  var S = {};
  var body, root, padCleanup = null;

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
  function path() { return (location.hash || "#/").replace(/^#/, "").split("?")[0]; }
  function go(p) { if (location.hash === "#" + p) { sync(); return; } location.hash = "#" + p; }
  function toast(msg) {
    var t = document.createElement("div");
    t.className = "zl-toast"; t.textContent = msg;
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
      u.lang = "zh-CN"; u.rate = rate || 0.8; u.pitch = 1;
      var v = zhVoice(); if (v) u.voice = v;
      if (done) u.onend = done;
      window.speechSynthesis.speak(u);
      return true;
    } catch (e) { return false; }
  }
  function stopSpeech() { try { if (window.speechSynthesis) window.speechSynthesis.cancel(); } catch (e) {} }

  /* -------------------------------------------------------------------- vocab */
  var byLesson = {};
  D.vocab.forEach(function (w) {
    if (!HANZI.test(w[0])) return;
    (byLesson[w[3]] = byLesson[w[3]] || []).push({ hanzi: w[0], pinyin: w[1], en: w[2], lesson: w[3] });
  });
  function lessonWords(n) { return (byLesson[n] || []).slice(); }
  function mixedWords(n) {
    var all = [];
    Object.keys(byLesson).forEach(function (k) { all = all.concat(byLesson[k]); });
    return shuffle(all).slice(0, n);
  }

  /* --------------------------------------------------------------------- root */
  function mount() {
    root = document.createElement("div");
    root.className = "zl";
    root.id = "zi-lab";
    root.hidden = true;
    root.innerHTML =
      '<div class="zl__bar">' +
        '<button class="zl-btn zl-btn--ghost" data-act="exit" aria-label="Leave the Exam Lab">✕</button>' +
        '<span class="zl__brand">Exam Lab<small>practice &amp; exams</small></span>' +
        '<span class="zl__spacer"></span>' +
        '<button class="zl-btn zl-btn--sm" data-act="menu">Menu</button>' +
      '</div>' +
      '<div class="zl__body" id="zl-body"></div>';
    document.body.appendChild(root);
    body = $("#zl-body", root);
    root.addEventListener("click", function (e) {
      var b = e.target.closest ? e.target.closest("[data-act]") : null;
      if (!b) return;
      var act = b.getAttribute("data-act");
      if (act === "exit") { stopSpeech(); go("/"); }
      if (act === "menu") { stopSpeech(); go("/exam"); }
    });
  }

  var lastHash = null;
  function sync() {
    lastHash = location.hash || "#/";
    var p = path();
    window.setTimeout(centerActiveNav, 150);
    if (p === "/exam" || p.indexOf("/exam/") === 0) {
      root.hidden = false;
      document.documentElement.style.overflow = "hidden";
      render(p);
    } else {
      if (!root.hidden) { stopSpeech(); cleanupPad(); root.hidden = true; document.documentElement.style.overflow = ""; }
      if (!APP_ROUTES[p] && p.indexOf("/speaking") !== 0 && p.indexOf("/listening") !== 0) location.replace("#/");
    }
  }
  function cleanupPad() { if (padCleanup) { try { padCleanup(); } catch (e) {} padCleanup = null; } }

  /* ------------------------------------------------------------------- router */
  function render(p) {
    cleanupPad();
    var seg = p.split("/");
    var view = seg[2] || "";
    var arg = seg[3] || "";
    root.scrollTop = 0;
    if (view === "dictation") { arg ? startDictation(arg) : renderDictationIndex(); return; }
    if (view === "radicals") { arg ? startRadical(arg) : renderRadicalIndex(); return; }
    if (view === "fix") { startFix(arg); return; }
    if (view === "build") { startBuild(arg); return; }
    if (view === "grammar") { arg ? (seg[4] ? startGrammar(arg, seg[4]) : renderGrammarLesson(arg)) : renderGrammarIndex(); return; }
    if (view === "measure") { arg ? (seg[4] ? startMeasure(arg, seg[4]) : renderMeasureLesson(arg)) : renderMeasureIndex(); return; }
    if (view === "tests") { renderTests(); return; }
    if (view === "test") { startExam(arg); return; }
    if (view === "stories") { renderStories(); return; }
    if (view === "story") { renderStory(arg); return; }
    renderHome();
  }

  /* --------------------------------------------------------------------- home */
  function renderHome() {
    var exams = read(K_EXAM, {});
    var dict = read(K_DICT, {});
    var bestList = D.exams.map(function (e) { return exams[e.id] ? exams[e.id].best : null; });
    var avg = 0, n = 0;
    bestList.forEach(function (b) { if (b != null) { avg += b; n++; } });
    var perPaper = D.exams.length ? flattenExam(D.exams[0]).length : 0;
    body.innerHTML =
      '<p class="zl-eyebrow">Zi · Exam Lab</p>' +
      '<h1>Practice and exams</h1>' +
      '<p>Everything here is built from the ' + D.vocab.length + ' words in your course: handwriting dictation, error hunting, sentence building, ' + D.exams.length + ' mock exams, ' + D.stories.length + ' graded stories, a grammar lab with ' + (D.grammarLab || []).length + ' lessons and a measure-word &amp; collocation lab with ' + (D.measureLab || []).length + ' topics.</p>' +
      '<div class="zl-card"><h3>Progress on this device</h3>' +
        '<p>' + (n ? "Mock exams finished: " + n + " of " + D.exams.length + " · average best score " + Math.round(avg / n) + "%" : "No mock exam finished yet.") + '</p>' +
        '<p>' + (Object.keys(dict).length ? "Dictation lessons practised: " + Object.keys(dict).length : "No dictation lesson practised yet.") + '</p>' +
      '</div>' +
      fullExamCard() +
      '<div class="zl-grid">' +
        card("Handwriting Dictation", "Listen to each word, then write it on the pad with your finger or stylus. No typing.", "#/exam/dictation", "28 lessons · slow audio") +
        card("dictate 2", "Type what you hear: pick a lesson, press play, then write the characters and the pinyin in the boxes and check yourself. No hints before you answer.", "#/dictation", "28 lessons · typed answers") +
        card("Radical Exam", "Only the radical is shown. Write a whole character that contains it on the pad, from memory, then check the radical really is one of its parts. Every radical in the book, mixed or band by band.", "#/exam/radicals", radGroups().length + " radicals") +
        card("Find the Mistake", "Sentences with one wrong word or two words swapped. Longer sentences, one grammar trap each.", "#/exam/fix", D.fixPool.length + " sentences") +
        card("Build Sentences", "Scrambled sentences with the grammar pattern named, so you practise structures, not just words.", "#/exam/build", D.buildPool.length + " sentences") +
        grammarCard() +
        measureCard() +
        card("Mock Exams", D.exams.length + " papers, " + perPaper + " questions each: characters from parts, pinyin, characters from pinyin, measure words, grammar, sentence building, error hunting, grammar patterns, reading and listening.", "#/exam/tests", D.exams.length + " papers · " + (D.exams.length * perPaper) + " questions") +
        card("Stories", D.stories.length + " stories that grow with your lessons, each with a glossary and questions.", "#/exam/stories", D.stories.length + " stories") +
      '</div>';
  }
  function grammarCard() {
    var pts = D.grammarLab || [];
    var total = 0;
    pts.forEach(function (p) { total += p.items.length; });
    if (!pts.length) return "";
    return '<a class="zl-card zl-card--link zl-card--hero" href="#/exam/grammar"><h3>Grammar Lab</h3>' +
      '<p>A full grammar explanation for every lesson with worked examples, the mistakes learners really make and ' + total + ' drills: multiple choice, fill in the blank, find the mistake, build the sentence, true or false and pick the correct sentence.</p>' +
      '<div class="zl-card__meta"><span class="zl-pill">' + pts.length + ' grammar lessons</span>' +
      '<span class="zl-pill">' + total + ' drills</span></div></a>';
  }
  function measureCard() {
    var ts = D.measureLab || [];
    if (!ts.length) return "";
    var total = 0, m = 0, c = 0;
    ts.forEach(function (t) { total += t.items.length; if (t.group === "measure") m++; else c++; });
    return '<a class="zl-card zl-card--link zl-card--hero" href="#/exam/measure"><h3>Measure &amp; Collocation Lab</h3>' +
      '<p>Focused drills on measure words and the words that go with them: 打电话, 看电视, 看书, sports with hands and feet, going to a place, talking with somebody, height like 1.80米, weight, age, price and the other combinations you need — ' + total + ' drills in six question types.</p>' +
      '<div class="zl-card__meta"><span class="zl-pill">' + m + ' measure topics</span>' +
      '<span class="zl-pill">' + c + ' collocation topics</span>' +
      '<span class="zl-pill">' + total + ' drills</span></div></a>';
  }
  function card(title, desc, href, meta) {
    return '<a class="zl-card zl-card--link" href="' + href + '"><h3>' + esc(title) + '</h3><p>' + esc(desc) + '</p>' +
      '<div class="zl-card__meta"><span class="zl-pill">' + esc(meta) + '</span></div></a>';
  }

  /* --------------------------------------------------------------- dictation */
  function renderDictationIndex() {
    var hist = read(K_DICT, {});
    var html = '<p class="zl-eyebrow">Dictation</p><h1>Handwriting dictation</h1>' +
      '<p>Listen, write the word on the pad, then check yourself. Use the speed buttons if the voice is too fast — 0.4× and 0.5× give you time to write.</p>' +
      '<div class="zl-grid">' +
      '<a class="zl-card zl-card--link" href="#/exam/dictation/mix"><h3>Mixed practice</h3><p>12 random words from the whole course.</p>' +
      '<div class="zl-card__meta"><span class="zl-pill">12 words</span></div></a>';
    for (var i = 1; i <= 28; i++) {
      var ws = lessonWords(i);
      if (!ws.length) continue;
      var h = hist[String(i)];
      html += '<a class="zl-card zl-card--link" href="#/exam/dictation/' + i + '">' +
        '<h3>Lesson ' + i + '</h3><p>' + ws.length + ' words</p>' +
        '<div class="zl-card__meta"><span class="zl-pill">' + ws.length + ' words</span>' +
        (h ? '<span class="zl-pill ' + (h.best >= 90 ? "zl-pill--good" : h.best >= 60 ? "zl-pill--mid" : "zl-pill--low") + '">best ' + h.best + '%</span>' : "") +
        '</div></a>';
    }
    html += '</div>';
    body.innerHTML = html;
  }

  function startDictation(key) {
    var words, title;
    if (key === "mix") { words = mixedWords(12); title = "Mixed practice"; }
    else { words = lessonWords(parseInt(key, 10)); title = "Lesson " + key; }
    if (!words.length) { toast("No words in that lesson."); renderDictationIndex(); return; }
    S.dict = { words: words, i: 0, title: title, key: String(key), rate: 0.8, hits: 0, missed: [], strokes: [], done: false };
    renderDictation();
  }

  function renderDictation() {
    cleanupPad();
    var d = S.dict;
    if (!d) { renderDictationIndex(); return; }
    if (d.done) return renderDictationResult();
    var w = d.words[d.i];
    var pct = Math.round((d.i / d.words.length) * 100);
    body.innerHTML =
      '<p class="zl-eyebrow">' + esc(d.title) + ' · Dictation</p>' +
      '<h1>Word ' + (d.i + 1) + ' of ' + d.words.length + '</h1>' +
      '<div class="zl-progress"><i style="width:' + pct + '%"></i></div>' +
      '<div class="zl-card">' +
        '<div class="zl-row">' +
          '<button class="zl-btn zl-btn--primary" id="dl-play">Play</button>' +
          '<button class="zl-btn" id="dl-again">Replay</button>' +
          '<span class="zl-seg" id="dl-rate">' +
            RATES.map(function (r) { return '<button type="button" data-rate="' + r + '" class="' + (r === d.rate ? "is-active" : "") + '">' + r + '×</button>'; }).join("") +
          '</span>' +
        '</div>' +
        '<div class="zl-pad"><div class="zl-pad__bg"></div><canvas id="dl-canvas"></canvas><span class="zl-pad__hint">write here</span></div>' +
        '<div class="zl-row">' +
          '<button class="zl-btn zl-btn--sm" id="dl-undo">Undo last stroke</button>' +
          '<button class="zl-btn zl-btn--sm" id="dl-clear">Clear</button>' +
          '<span class="zl__spacer"></span>' +
          '<button class="zl-btn zl-btn--sm" id="dl-show">Show answer</button>' +
        '</div>' +
        '<div id="dl-answer" class="zl-feedback" hidden></div>' +
      '</div>' +
      '<div class="zl-row"><button class="zl-btn zl-btn--sm" data-act="menu">All lessons</button></div>';

    var canvas = $("#dl-canvas", body);
    var pad = attachPad(canvas, d.strokes);

    $("#dl-play", body).addEventListener("click", function () { speak(w.hanzi, d.rate); });
    $("#dl-again", body).addEventListener("click", function () { speak(w.hanzi, d.rate); });
    $$("#dl-rate button", body).forEach(function (b) {
      b.addEventListener("click", function () {
        d.rate = parseFloat(b.getAttribute("data-rate"));
        $$("#dl-rate button", body).forEach(function (x) { x.classList.toggle("is-active", x === b); });
        speak(w.hanzi, d.rate);
      });
    });
    $("#dl-undo", body).addEventListener("click", function () { d.strokes.pop(); pad.redraw(); });
    $("#dl-clear", body).addEventListener("click", function () { d.strokes.length = 0; pad.redraw(); });
    $("#dl-show", body).addEventListener("click", function () {
      var box = $("#dl-answer", body);
      box.hidden = false;
      box.innerHTML =
        '<strong>Answer</strong>' +
        '<p class="zl-zh" lang="zh-CN">' + esc(w.hanzi) + '</p>' +
        '<p>' + esc(w.pinyin) + ' — ' + esc(w.en) + '</p>' +
        '<div class="zl-row">' +
          '<button class="zl-btn zl-btn--primary zl-btn--sm" id="dl-hit">I wrote it correctly</button>' +
          '<button class="zl-btn zl-btn--sm" id="dl-miss">I missed it</button>' +
        '</div>';
      $("#dl-hit", body).addEventListener("click", function () { d.hits++; nextDictation(); });
      $("#dl-miss", body).addEventListener("click", function () { d.missed.push(w.hanzi); nextDictation(); });
      if (box.scrollIntoView) box.scrollIntoView({ block: "nearest" });
    });

    window.setTimeout(function () { speak(w.hanzi, d.rate); }, 250);
  }

  function nextDictation() {
    var d = S.dict;
    d.i++;
    d.strokes = [];
    if (d.i >= d.words.length) {
      d.done = true;
      var pct = Math.round((d.hits / d.words.length) * 100);
      var hist = read(K_DICT, {});
      if (d.key !== "mix") {
        var k = String(d.key);
        var prev = hist[k];
        hist[k] = { best: prev ? Math.max(prev.best, pct) : pct, last: pct };
        write(K_DICT, hist);
      }
      return renderDictationResult();
    }
    renderDictation();
  }

  function renderDictationResult() {
    var d = S.dict;
    var pct = Math.round((d.hits / d.words.length) * 100);
    body.innerHTML =
      '<p class="zl-eyebrow">' + esc(d.title) + ' · result</p>' +
      '<h1>' + pct + '% written correctly</h1>' +
      '<div class="zl-card">' +
        '<div class="zl-score"><strong>' + pct + '%</strong><span>' + d.hits + ' of ' + d.words.length + ' words</span></div>' +
        (d.missed.length ? '<p>Words to practise again:</p><p class="zl-q" lang="zh-CN">' + esc(d.missed.join(" ")) + '</p>' : '<p>Every word written — try a faster speed or the next lesson.</p>') +
      '</div>' +
      '<div class="zl-row">' +
        '<a class="zl-btn zl-btn--primary" href="#/exam/dictation/' + esc(d.key) + '">Practise again</a>' +
        '<a class="zl-btn" href="#/exam/dictation">All lessons</a>' +
      '</div>';
  }

  function attachPad(canvas, store) {
    var ctx = canvas && canvas.getContext ? canvas.getContext("2d") : null;
    if (!ctx) return { redraw: function () {}, size: function () {} };
    var dpr = Math.min(window.devicePixelRatio || 1, 2);
    var cur = null;
    function size() {
      var w = canvas.parentNode.clientWidth || 320;
      var h = Math.min(Math.round(w * 0.62), 380);
      canvas.style.height = h + "px";
      canvas.width = Math.round(w * dpr);
      canvas.height = Math.round(h * dpr);
      ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
      ctx.lineWidth = 6; ctx.lineCap = "round"; ctx.lineJoin = "round"; ctx.strokeStyle = "#1f2a22";
      redraw();
    }
    function redraw() {
      ctx.clearRect(0, 0, canvas.width, canvas.height);
      store.forEach(function (st) {
        if (!st.length) return;
        ctx.beginPath();
        st.forEach(function (p, k) { if (k) ctx.lineTo(p[0], p[1]); else ctx.moveTo(p[0], p[1]); });
        ctx.stroke();
      });
    }
    function pos(e) {
      var r = canvas.getBoundingClientRect();
      return [e.clientX - r.left, e.clientY - r.top];
    }
    function down(e) {
      e.preventDefault();
      try { canvas.setPointerCapture(e.pointerId); } catch (err) {}
      cur = [pos(e)];
      store.push(cur);
      ctx.beginPath();
      ctx.arc(cur[0][0], cur[0][1], 3, 0, Math.PI * 2);
      ctx.fillStyle = "#1f2a22"; ctx.fill();
      ctx.beginPath();
      ctx.moveTo(cur[0][0], cur[0][1]);
    }
    function move(e) {
      if (!cur) return;
      e.preventDefault();
      var p = pos(e), last = cur[cur.length - 1];
      if (Math.abs(p[0] - last[0]) + Math.abs(p[1] - last[1]) < 1.5) return;
      cur.push(p);
      ctx.lineTo(p[0], p[1]);
      ctx.stroke();
    }
    function up() { cur = null; }
    canvas.addEventListener("pointerdown", down);
    canvas.addEventListener("pointermove", move);
    canvas.addEventListener("pointerup", up);
    canvas.addEventListener("pointercancel", up);
    size();
    window.addEventListener("resize", size);
    padCleanup = function () { window.removeEventListener("resize", size); };
    return { redraw: redraw, size: size };
  }

  /* ------------------------------------------------------------- radical exam */
  var K_RAD = "zi-lab-radicals";
  var RAD_INDEX = null;

  function radGroups() { return D.radicalGroups || []; }

  /* char -> { group, entry } so a typed answer can be checked against the book */
  function radIndex() {
    if (RAD_INDEX) return RAD_INDEX;
    RAD_INDEX = {};
    radGroups().forEach(function (g) {
      (g.chars || []).forEach(function (c) {
        if (!RAD_INDEX[c.char]) RAD_INDEX[c.char] = { group: g, entry: c };
      });
    });
    return RAD_INDEX;
  }

  function radPartsHTML(parts) {
    return (parts || []).map(function (p, i) {
      return '<span lang="zh-CN"' + (i === 0 ? ' class="zl-radpart"' : '') + '>' + esc(p) + '</span>';
    }).join('<i>+</i>');
  }

  function radListHTML(group) {
    return '<p class="zl-radlist__title">Characters in your book with ' + esc(group.radical) + '</p>' +
      '<div class="zl-radlist">' + (group.chars || []).map(function (c) {
        return '<div class="zl-radrow">' +
          '<b lang="zh-CN">' + esc(c.char) + '</b>' +
          '<span class="zl-radbreak" lang="zh-CN">' + radPartsHTML(c.parts) + '</span>' +
          '<small>' + esc(c.pinyin) + (c.en ? ' — ' + esc(c.en) : '') + '</small>' +
        '</div>';
      }).join("") + '</div>';
  }

  /* One radical is shown. The learner writes any whole character that really
     contains it — on the pad, from memory — and then checks the answer: the
     characters of the book with that radical are listed with their parts, so the
     radical can be confirmed as one of the parts of the character written. */
  function radicalWidget(host, group, opts) {
    opts = opts || {};
    var radical = group.radical;
    var chars = group.chars || [];
    var accepted = chars.map(function (c) { return c.char; });
    var byChar = {};
    chars.forEach(function (c) { byChar[c.char] = c; });
    var done = false;

    host.innerHTML =
      (opts.prompt === "" ? "" : '<p class="zl-prompt">' + esc(opts.prompt || "Write a whole character that contains this radical — from memory.") + '</p>') +
      '<div class="zl-radical" lang="zh-CN">' + esc(radical) + '</div>' +
      '<div class="zl-pad"><div class="zl-pad__bg"></div><canvas></canvas><span class="zl-pad__hint">write the whole character</span></div>' +
      '<div class="zl-row">' +
        '<button class="zl-btn zl-btn--sm" type="button" data-rad="undo">Undo last stroke</button>' +
        '<button class="zl-btn zl-btn--sm" type="button" data-rad="clear">Clear</button>' +
        '<span class="zl__spacer"></span>' +
        '<button class="zl-btn zl-btn--primary zl-btn--sm" type="button" data-rad="check">Check</button>' +
      '</div>' +
      '<div class="zl-inputrow zl-inputrow--soft">' +
        '<input class="zl-input zl-input--sm" type="text" lang="zh-CN" inputmode="text" autocomplete="off" autocapitalize="off" spellcheck="false" placeholder="Or type it to check the character" aria-label="Type the character you wrote">' +
      '</div>' +
      '<div data-rad="out"></div>';

    var input = $("input", host), out = $('[data-rad="out"]', host);
    var checkBtn = $('[data-rad="check"]', host);
    var strokes = [];
    var pad = attachPad($("canvas", host), strokes);

    $('[data-rad="undo"]', host).addEventListener("click", function () { strokes.pop(); pad.redraw(); });
    $('[data-rad="clear"]', host).addEventListener("click", function () { strokes.length = 0; pad.redraw(); });
    checkBtn.addEventListener("click", check);
    input.addEventListener("keydown", function (e) { if (e.key === "Enter") check(); });

    /* One settled answer: show the verdict, score it once, then offer the way on. */
    function finish(correct, inner) {
      if (done) return;
      done = true;
      input.disabled = true;
      checkBtn.disabled = true;
      out.innerHTML = '<div class="zl-feedback ' + (correct ? "is-right" : "is-wrong") + '">' +
        '<strong>' + (correct ? "Correct" : "Not quite") + '</strong>' +
        (inner || '<p>' + esc(correct
          ? "Your character does contain " + radical + "."
          : "That character does not contain " + radical + ".") + '</p>') +
        (opts.why ? '<p>' + esc(opts.why) + '</p>' : "") +
      '</div>';
      opts.onDone && opts.onDone(correct);
      if (opts.nextLabel && opts.onNext) {
        var row = document.createElement("div");
        row.className = "zl-row";
        row.style.marginTop = "12px";
        var b = document.createElement("button");
        b.className = "zl-btn zl-btn--primary";
        b.type = "button";
        b.textContent = opts.nextLabel;
        b.addEventListener("click", function () { opts.onNext(); });
        row.appendChild(b);
        host.appendChild(row);
      }
    }

    /* No typed answer yet: show every character of the book with this radical and
       let the learner hold their own writing against the list. */
    function selfCheck(intro, question) {
      out.innerHTML = '<div class="zl-feedback">' +
        '<strong>' + esc(intro) + '</strong>' +
        (question ? '<p class="zl-radquestion">' + esc(question) + '</p>' : "") +
        radListHTML(group) +
        '<div class="zl-row">' +
          '<button class="zl-btn zl-btn--primary zl-btn--sm" type="button" data-rad="hit">Yes — it is one of these</button>' +
          '<button class="zl-btn zl-btn--sm" type="button" data-rad="miss">No — I missed it</button>' +
        '</div>' +
      '</div>';
      $('[data-rad="hit"]', out).addEventListener("click", function () { finish(true); });
      $('[data-rad="miss"]', out).addEventListener("click", function () { finish(false); });
      if (out.scrollIntoView) { try { out.scrollIntoView({ block: "nearest" }); } catch (e) {} }
    }

    function check() {
      if (done) return;
      var val = String(input.value || "").replace(/\s+/g, "");
      if (!val) {
        return selfCheck("Check yourself",
          "Does the character you wrote contain " + radical + "? Here is every character of your book with that radical:");
      }
      if (val.length > 1) { val = val.charAt(0); input.value = val; }
      if (accepted.indexOf(val) >= 0) {
        var entry = byChar[val];
        return finish(true,
          '<p><span class="zl-zh" lang="zh-CN">' + esc(val) + '</span> = ' + esc((entry.parts || []).join(" + ")) + '</p>' +
          '<p>' + esc(entry.pinyin) + (entry.en ? ' — ' + esc(entry.en) : '') + '</p>' +
          '<p>' + esc(radical) + ' really is one of its parts.</p>');
      }
      var other = radIndex()[val];
      if (other) {
        return finish(false,
          '<p><span class="zl-zh" lang="zh-CN">' + esc(val) + '</span> = ' + esc((other.entry.parts || []).join(" + ")) +
            ' — that is ' + esc(other.group.radical) + ', not ' + esc(radical) + '.</p>' + radListHTML(group));
      }
      selfCheck("Not in your book",
        "“" + val + "” is not one of the characters with " + radical + " in this book, so it is not marked. Compare what you wrote with the list — does it contain " + radical + "?");
    }
  }

  function renderRadicalIndex() {
    var pool = radGroups();
    var hist = read(K_RAD, {});
    var scopes = [];
    pool.forEach(function (g) {
      (g.chars || []).forEach(function (c) { if (c.scope && scopes.indexOf(c.scope) < 0) scopes.push(c.scope); });
    });
    function meta(key, n) {
      var h = hist[key];
      return '<div class="zl-card__meta"><span class="zl-pill">' + n + ' radicals</span>' +
        (h ? '<span class="zl-pill ' + (h.best >= 90 ? "zl-pill--good" : h.best >= 60 ? "zl-pill--mid" : "zl-pill--low") + '">best ' + h.best + '%</span>' : "") +
        '</div>';
    }
    var html = '<p class="zl-eyebrow">Radicals</p><h1>Radical exam</h1>' +
      '<p>Only the radical is shown — one character, on its own. Write a whole character that contains it on the pad, from memory, then check the answer: every character in your book with that radical is listed with its parts, so you can see whether the radical really was inside the character you wrote. Mixed practice walks through every radical in the book; the other cards go band by band, lesson by lesson.</p>' +
      '<div class="zl-grid">' +
      '<a class="zl-card zl-card--link zl-card--hero" href="#/exam/radicals/mix"><h3>Mixed · all radicals</h3>' +
      '<p>All ' + pool.length + ' radicals of the whole book, in random order.</p>' + meta("mix", pool.length) + '</a>';
    scopes.forEach(function (sc) {
      var n = pool.filter(function (g) {
        return (g.chars || []).some(function (c) { return c.scope === sc; });
      }).length;
      html += '<a class="zl-card zl-card--link" href="#/exam/radicals/' + encodeURIComponent(sc) + '">' +
        '<h3>' + esc(sc) + '</h3><p>' + n + ' radicals</p>' + meta(sc, n) + '</a>';
    });
    html += '</div><div class="zl-row"><a class="zl-btn" href="#/exam">Menu</a></div>';
    body.innerHTML = html;
  }

  function startRadical(key) {
    key = decodeURIComponent(key);
    var pool = radGroups().filter(function (g) {
      return key === "mix" || (g.chars || []).some(function (c) { return c.scope === key; });
    });
    if (!pool.length) { renderRadicalIndex(); return; }
    if (key === "mix") pool = shuffle(pool);
    S.rad = { pool: pool, i: 0, hits: 0, missed: [], strokes: [], key: key,
      title: key === "mix" ? "Mixed · all radicals" : key, done: false };
    renderRadical();
  }

  function renderRadical() {
    cleanupPad();
    var d = S.rad;
    if (!d) { renderRadicalIndex(); return; }
    if (d.done) return renderRadicalResult();
    var g = d.pool[d.i];
    var pct = Math.round((d.i / d.pool.length) * 100);
    body.innerHTML =
      '<p class="zl-eyebrow">' + esc(d.title) + ' · Radicals</p>' +
      '<h1>Radical ' + (d.i + 1) + ' of ' + d.pool.length + '</h1>' +
      '<div class="zl-progress"><i style="width:' + pct + '%"></i></div>' +
      '<div class="zl-card" id="rd-card"></div>' +
      '<div class="zl-row"><a class="zl-btn zl-btn--sm" href="#/exam/radicals">Radical exam menu</a></div>';
    radicalWidget($("#rd-card", body), g, {
      prompt: "Write one whole character that contains this radical — from memory. Then check that the radical really is one of its parts.",
      onDone: function (correct) {
        if (correct) d.hits++; else d.missed.push(g.radical);
      },
      nextLabel: d.i + 1 === d.pool.length ? "See my result" : "Next radical",
      onNext: function () { nextRadical(); }
    });
  }

  function nextRadical() {
    var d = S.rad;
    d.i++;
    d.strokes = [];
    if (d.i >= d.pool.length) {
      d.done = true;
      var pct = Math.round((d.hits / d.pool.length) * 100);
      var hist = read(K_RAD, {});
      var prev = hist[d.key];
      hist[d.key] = { best: prev ? Math.max(prev.best, pct) : pct, last: pct };
      write(K_RAD, hist);
      return renderRadicalResult();
    }
    renderRadical();
  }

  function renderRadicalResult() {
    var d = S.rad;
    var pct = Math.round((d.hits / d.pool.length) * 100);
    body.innerHTML =
      '<p class="zl-eyebrow">' + esc(d.title) + ' · result</p>' +
      '<h1>' + pct + '% written correctly</h1>' +
      '<div class="zl-card">' +
        '<div class="zl-score"><strong>' + pct + '%</strong><span>' + d.hits + ' of ' + d.pool.length + ' radicals</span></div>' +
        (d.missed.length
          ? '<p>Radicals to practise again:</p><p class="zl-q" lang="zh-CN">' + esc(d.missed.join(" ")) + '</p>'
          : '<p>Every radical matched with a character — try the mixed set or the next band.</p>') +
      '</div>' +
      '<div class="zl-row">' +
        '<a class="zl-btn zl-btn--primary" href="#/exam/radicals/' + encodeURIComponent(d.key) + '">Practise again</a>' +
        '<a class="zl-btn" href="#/exam/radicals">Radical exam menu</a>' +
      '</div>';
  }

  /* -------------------------------------------------------- question rendering */
  function mountQuestion(host, q, hooks) {
    if (q.kind === "mc" || q.kind === "read") return mountMc(host, q, hooks);
    if (q.kind === "listen") return mountListen(host, q, hooks);
    if (q.kind === "fix") return mountFix(host, q, hooks);
    if (q.kind === "build") return mountBuild(host, q, hooks);
    if (q.kind === "radical") return mountRadical(host, q, hooks);
    if (q.kind === "pinyin") return mountPinyin(host, q, hooks);
    if (q.kind === "hanzi") return mountHanzi(host, q, hooks);
    if (q.kind === "fill") return mountFill(host, q, hooks);
    if (q.kind === "tf") return mountTf(host, q, hooks);
    if (q.kind === "pick") return mountPick(host, q, hooks);
  }

  function markOptions(box, item, idx) {
    $$(".zl-opt", box).forEach(function (x, k) {
      x.disabled = true;
      if (k === item.answer) x.classList.add("is-right");
      if (k === idx && idx !== item.answer) x.classList.add("is-wrong");
    });
  }

  function optionButtons(box, item, zhSpan, onPick) {
    (item.options || []).forEach(function (o, idx) {
      var b = document.createElement("button");
      b.className = "zl-opt";
      b.type = "button";
      b.innerHTML = '<b>' + "ABCD".charAt(idx) + '</b><span' + (zhSpan ? ' lang="zh-CN"' : "") + '>' + esc(o) + '</span>';
      b.addEventListener("click", function () {
        if (box.dataset.done) return;
        box.dataset.done = "1";
        onPick(idx, box);
      });
      box.appendChild(b);
    });
  }

  function qHeader(q) {
    var html = '<p class="zl-eyebrow">' + esc(q.part) + '</p>';
    if (q.hint) html += '<p class="zl-prompt">' + esc(q.hint) + '</p>';
    return html;
  }

  function feedbackHTML(correct, why, extra) {
    return '<div class="zl-feedback ' + (correct ? "is-right" : "is-wrong") + '">' +
      '<strong>' + (correct ? "Correct" : "Not quite") + '</strong>' +
      (extra || "") +
      (why ? '<p>' + esc(why) + '</p>' : "") +
      '</div>';
  }

  function nextButton(host, hooks, label) {
    var wrap = document.createElement("div");
    wrap.className = "zl-row";
    wrap.style.marginTop = "14px";
    var b = document.createElement("button");
    b.className = "zl-btn zl-btn--primary";
    b.textContent = label || "Next";
    b.addEventListener("click", function () { hooks.onNext && hooks.onNext(); });
    wrap.appendChild(b);
    host.appendChild(wrap);
  }

  function mountMc(host, q, hooks) {
    var item = q.item;
    var opts = item.options || [];
    host.innerHTML = qHeader(q) +
      '<div class="zl-q zl-q--sent" lang="zh-CN">' + esc(item.zh).replace(/___/g, '<span class="zl-blank"></span>') + '</div>' +
      (item.q && q.kind !== "mc" ? '<p class="zl-prompt">' + esc(item.q) + '</p>' : "") +
      '<div class="zl-options"></div>';
    var box = $(".zl-options", host);
    opts.forEach(function (o, idx) {
      var b = document.createElement("button");
      b.className = "zl-opt";
      b.type = "button";
      b.innerHTML = '<b>' + "ABCD".charAt(idx) + '</b><span lang="zh-CN">' + esc(o) + '</span>';
      b.addEventListener("click", function () {
        if (box.dataset.done) return;
        box.dataset.done = "1";
        var correct = idx === item.answer;
        $$(".zl-opt", box).forEach(function (x, k) {
          x.disabled = true;
          if (k === item.answer) x.classList.add("is-right");
          if (k === idx && !correct) x.classList.add("is-wrong");
        });
        var fb = document.createElement("div");
        fb.innerHTML = feedbackHTML(correct, item.why || "");
        host.appendChild(fb.firstChild);
        hooks.onAnswer && hooks.onAnswer(correct);
        if (hooks.onNext) nextButton(host, hooks, hooks.nextLabel);
      });
      box.appendChild(b);
    });
  }

  function mountListen(host, q, hooks) {
    var item = q.item;
    host.innerHTML = qHeader(q) +
      '<div class="zl-row" style="margin-bottom:12px">' +
        '<button class="zl-audio" id="ls-play" aria-label="Play the audio">▶</button>' +
        '<span class="zl-seg" id="ls-rate"><button type="button" data-r="0.6">0.6×</button><button type="button" data-r="0.8" class="is-active">0.8×</button><button type="button" data-r="1">1×</button></span>' +
      '</div>' +
      '<p class="zl-prompt" id="ls-q">' + esc(item.q) + '</p>' +
      '<div class="zl-options"></div>' +
      '<div id="ls-more"></div>';
    var rate = 0.8;
    $("#ls-play", host).addEventListener("click", function () { speak(item.audio, rate); });
    $$("#ls-rate button", host).forEach(function (b) {
      b.addEventListener("click", function () {
        rate = parseFloat(b.getAttribute("data-r"));
        $$("#ls-rate button", host).forEach(function (x) { x.classList.toggle("is-active", x === b); });
        speak(item.audio, rate);
      });
    });
    window.setTimeout(function () { speak(item.audio, rate); }, 300);

    var opts = item.options || [];
    var box = $(".zl-options", host);
    opts.forEach(function (o, idx) {
      var b = document.createElement("button");
      b.className = "zl-opt";
      b.type = "button";
      b.innerHTML = '<b>' + "ABCD".charAt(idx) + '</b><span' + (item.mode === "text" ? ' lang="zh-CN"' : "") + '>' + esc(o) + '</span>';
      b.addEventListener("click", function () {
        if (box.dataset.done) return;
        box.dataset.done = "1";
        var correct = idx === item.answer;
        $$(".zl-opt", box).forEach(function (x, k) {
          x.disabled = true;
          if (k === item.answer) x.classList.add("is-right");
          if (k === idx && !correct) x.classList.add("is-wrong");
        });
        var extra = '<p class="zl-zh" lang="zh-CN">' + esc(item.audio) + '</p><p>' + esc(item.pinyin) + ' — ' + esc(item.en) + '</p>';
        var fb = document.createElement("div");
        fb.innerHTML = feedbackHTML(correct, item.why || "", extra);
        host.appendChild(fb.firstChild);
        hooks.onAnswer && hooks.onAnswer(correct);
        if (hooks.onNext) nextButton(host, hooks, hooks.nextLabel);
      });
      box.appendChild(b);
    });
  }

  function mountFix(host, q, hooks) {
    var item = q.item;
    var tokens = item.tokens || [];
    var swap = item.mode === "swap";
    host.innerHTML = qHeader(q) +
      (swap
        ? '<p class="zl-prompt">Two words are in the wrong order. Tap the two words that should swap places.</p>'
        : '<p class="zl-prompt">One word is wrong. Tap it.</p>') +
      '<div class="zl-chips" id="fx-tokens"></div>' +
      '<div class="zl-options" id="fx-fixes" hidden></div>' +
      '<div id="fx-out"></div>';
    var chipsBox = $("#fx-tokens", host);
    var picked = [];
    var locked = false;
    tokens.forEach(function (t, idx) {
      var b = document.createElement("button");
      b.className = "zl-chip";
      b.type = "button";
      b.lang = "zh-CN";
      b.textContent = t;
      b.addEventListener("click", function () {
        if (locked || b.classList.contains("is-picked")) return;
        picked.push(idx);
        b.classList.add("is-picked");
        if (swap && picked.length === 2) return gradeSwap();
        if (!swap) {
          $$(".zl-chip", chipsBox).forEach(function (x, k) { if (k !== idx) x.classList.remove("is-picked"); });
          picked = [idx];
          showFixes(idx);
        }
      });
      chipsBox.appendChild(b);
    });

    function showFixes(idx) {
      var box = $("#fx-fixes", host);
      box.hidden = false;
      box.innerHTML = "";
      item.fixes.forEach(function (f, k) {
        var b = document.createElement("button");
        b.className = "zl-opt";
        b.type = "button";
        b.innerHTML = '<b>' + "ABC".charAt(k) + '</b><span lang="zh-CN">' + esc(f) + '</span>';
        b.addEventListener("click", function () {
          if (locked) return;
          locked = true;
          var correct = idx === item.wrong && k === item.answer;
          $$(".zl-opt", box).forEach(function (x, m) {
            x.disabled = true;
            if (m === item.answer) x.classList.add("is-right");
            if (m === k && !correct) x.classList.add("is-wrong");
          });
          var fixed = tokens.slice();
          fixed[item.wrong] = item.fixes[item.answer];
          var extra = '<p class="zl-zh" lang="zh-CN">' + esc(fixed.join("")) + '</p>';
          var fb = document.createElement("div");
          fb.innerHTML = feedbackHTML(correct, item.why || "", extra);
          $("#fx-out", host).appendChild(fb.firstChild);
          hooks.onAnswer && hooks.onAnswer(correct);
          if (hooks.onNext) nextButton(host, hooks, hooks.nextLabel);
        });
        box.appendChild(b);
      });
    }

    function gradeSwap() {
      locked = true;
      var a = Math.min(picked[0], picked[1]), b2 = Math.max(picked[0], picked[1]);
      var pa = Math.min(item.pair[0], item.pair[1]), pb = Math.max(item.pair[0], item.pair[1]);
      var correct = a === pa && b2 === pb;
      $$(".zl-chip", chipsBox).forEach(function (x, k) {
        if (k === a || k === b2) x.classList.add(correct ? "is-right" : "is-wrong");
      });
      var fixed = tokens.slice();
      var tmp = fixed[item.pair[0]]; fixed[item.pair[0]] = fixed[item.pair[1]]; fixed[item.pair[1]] = tmp;
      var extra = '<p class="zl-zh" lang="zh-CN">' + esc(fixed.join("")) + '</p>';
      var fb = document.createElement("div");
      fb.innerHTML = feedbackHTML(correct, item.why || "", extra);
      $("#fx-out", host).appendChild(fb.firstChild);
      hooks.onAnswer && hooks.onAnswer(correct);
      if (hooks.onNext) nextButton(host, hooks, hooks.nextLabel);
    }
  }

  function mountBuild(host, q, hooks) {
    var item = q.item;
    var words = item.words || [];
    var scrambled = shuffle(words);
    if (scrambled.join("") === words.join("") && words.length > 1) scrambled = shuffled2(words);
    host.innerHTML = qHeader(q) +
      '<p class="zl-prompt">Meaning: ' + esc(item.en || "") + '</p>' +
      '<div class="zl-answerline" id="bd-line"></div>' +
      '<div class="zl-chips" id="bd-pool"></div>' +
      '<div class="zl-row"><button class="zl-btn zl-btn--primary" id="bd-check">Check</button>' +
      '<button class="zl-btn zl-btn--sm" id="bd-reset">Clear</button></div>' +
      '<div id="bd-out"></div>';
    var line = $("#bd-line", host), pool = $("#bd-pool", host);
    var order = [];
    var done = false;

    function draw() {
      line.innerHTML = "";
      order.forEach(function (poolIdx, pos) {
        var b = document.createElement("button");
        b.className = "zl-chip";
        b.type = "button"; b.lang = "zh-CN";
        b.textContent = scrambled[poolIdx];
        b.addEventListener("click", function () {
          if (done) return;
          order.splice(pos, 1);
          draw();
        });
        line.appendChild(b);
      });
      pool.innerHTML = "";
      scrambled.forEach(function (w, idx) {
        var used = order.indexOf(idx) !== -1;
        var b = document.createElement("button");
        b.className = "zl-chip" + (used ? " is-used" : "");
        b.type = "button"; b.lang = "zh-CN";
        b.textContent = w;
        b.addEventListener("click", function () {
          if (done || used) return;
          order.push(idx);
          draw();
        });
        pool.appendChild(b);
      });
      $("#bd-check", host).disabled = order.length !== scrambled.length;
    }
    draw();

    $("#bd-reset", host).addEventListener("click", function () { if (done) return; order.length = 0; draw(); });
    $("#bd-check", host).addEventListener("click", function () {
      if (done) return;
      done = true;
      var chosenWords = order.map(function (i) { return scrambled[i]; });
      var picked = chosenWords.join("").replace(/[。？！，、；：\s]/g, "");
      var target = String(item.answer).replace(/[。？！，、\s]/g, "");
      var correct = picked === target;
      var extra = '<p class="zl-zh" lang="zh-CN">' + esc(item.answer) + '</p><p>' + esc(item.pinyin || "") + '</p><p>' + esc(item.en || "") + '</p>';
      var fb = document.createElement("div");
      fb.innerHTML = feedbackHTML(correct, item.why || "", extra);
      $("#bd-out", host).appendChild(fb.firstChild);
      $("#bd-check", host).disabled = true;
      hooks.onAnswer && hooks.onAnswer(correct);
      if (hooks.onNext) nextButton(host, hooks, hooks.nextLabel);
    });
  }
  function shuffled2(words) {
    var r = words.slice();
    var a = r.shift();
    r.push(a);
    return r;
  }

  /* ------------------------------------------------------- radicals and writing */
  /* Exam question: only the radical is shown, the learner writes a character that
     really contains it, then checks the radical against the character's parts. */
  function mountRadicalWrite(host, q, hooks) {
    var item = q.item;
    host.innerHTML = qHeader(q) + '<div id="zl-rad-write"></div>';
    radicalWidget($("#zl-rad-write", host), { radical: item.radical, chars: item.chars || [] }, {
      prompt: q.hint ? "" : (item.q || "Write a whole character that contains this radical — from memory."),
      why: item.why || "",
      onDone: function (correct) {
        hooks.onAnswer && hooks.onAnswer(correct);
        if (hooks.onNext) nextButton(host, hooks, hooks.nextLabel);
      }
    });
  }

  function mountRadical(host, q, hooks) {
    var item = q.item;
    if (!item.options) return mountRadicalWrite(host, q, hooks);
    var parts = item.parts || null;
    var head = parts
      ? '<div class="zl-parts">' + parts.map(function (p) { return '<span lang="zh-CN">' + esc(p) + '</span>'; }).join('<i>+</i>') + '</div>'
      : '<div class="zl-q zl-q--sent zl-zh" lang="zh-CN">' + esc(item.char) + '</div>';
    host.innerHTML = qHeader(q) +
      '<p class="zl-prompt">' + esc(item.q || "Choose the character.") + '</p>' + head +
      '<div class="zl-options"></div>';
    var box = $(".zl-options", host);
    optionButtons(box, item, true, function (idx) {
      var correct = idx === item.answer;
      markOptions(box, item, idx);
      var fb = document.createElement("div");
      fb.innerHTML = feedbackHTML(correct, item.why || "",
        '<p class="zl-zh" lang="zh-CN">' + esc(item.options[item.answer]) + '</p>');
      host.appendChild(fb.firstChild);
      hooks.onAnswer && hooks.onAnswer(correct);
      if (hooks.onNext) nextButton(host, hooks, hooks.nextLabel);
    });
  }

  var MARKS = {
    a: ["ā", "á", "ǎ", "à"], e: ["ē", "é", "ě", "è"], i: ["ī", "í", "ǐ", "ì"],
    o: ["ō", "ó", "ǒ", "ò"], u: ["ū", "ú", "ǔ", "ù"], "\u00fc": ["ǖ", "ǘ", "ǚ", "ǜ"]
  };
  function tonedSyllable(tok) {
    var m = /^([a-züv:]+)([0-5])$/.exec(tok);
    if (!m) return tok;
    var base = m[1].replace(/u:/g, "\u00fc").replace(/v/g, "\u00fc");
    var tone = parseInt(m[2], 10);
    if (!tone) return base;
    var at = -1;
    if (base.indexOf("a") >= 0) at = base.indexOf("a");
    else if (base.indexOf("e") >= 0) at = base.indexOf("e");
    else if (base.indexOf("ou") >= 0) at = base.indexOf("o");
    else {
      for (var i = base.length - 1; i >= 0; i--) {
        if ("iou\u00fc".indexOf(base.charAt(i)) >= 0) { at = i; break; }
      }
    }
    if (at < 0) return base;
    var v = base.charAt(at);
    return base.slice(0, at) + MARKS[v][tone - 1] + base.slice(at + 1);
  }
  function normPinyin(s) {
    var raw = String(s == null ? "" : s).toLowerCase().replace(/[\u2019'`\-\u00b7]/g, " ").replace(/\s+/g, " ").trim();
    if (!raw) return "";
    return raw.split(" ").map(tonedSyllable).join("").replace(/v/g, "\u00fc");
  }

  function mountPinyin(host, q, hooks) {
    var item = q.item;
    var accepted = [item.answer].concat(item.accept || []).map(normPinyin);
    host.innerHTML = qHeader(q) +
      '<p class="zl-prompt">Write the pinyin of this word, tones included.</p>' +
      '<div class="zl-q zl-q--sent zl-zh" lang="zh-CN">' + esc(item.zh) + '</div>' +
      '<p class="zl-prompt">' + esc(item.en || "") + '</p>' +
      '<div class="zl-row" style="margin-top:10px">' +
        '<input class="zl-input" id="py-in" type="text" autocomplete="off" autocapitalize="off" spellcheck="false" placeholder="xuéxí or xue2 xi2" aria-label="Pinyin answer">' +
        '<button class="zl-btn zl-btn--primary" id="py-check" type="button">Check</button>' +
      '</div>' +
      '<p class="zl-hintline">Tone marks (xuéxí) and tone numbers (xue2 xi2) are both accepted.</p>' +
      '<div id="py-out"></div>';
    var input = $("#py-in", host), out = $("#py-out", host), done = false;
    function submit() {
      if (done) return;
      var val = normPinyin(input.value);
      if (!val) { toast("Type the pinyin first."); return; }
      done = true;
      var correct = accepted.indexOf(val) >= 0;
      var extra = '<p class="zl-zh" lang="zh-CN">' + esc(item.zh) + '</p><p><b>' + esc(item.answer) + '</b> — ' + esc(item.en || "") + '</p>';
      var fb = document.createElement("div");
      fb.innerHTML = feedbackHTML(correct, item.why || "", extra);
      out.appendChild(fb.firstChild);
      input.disabled = true;
      $("#py-check", host).disabled = true;
      hooks.onAnswer && hooks.onAnswer(correct);
      if (hooks.onNext) nextButton(host, hooks, hooks.nextLabel);
    }
    $("#py-check", host).addEventListener("click", submit);
    input.addEventListener("keydown", function (e) { if (e.key === "Enter") submit(); });
  }

  function mountHanzi(host, q, hooks) {
    var item = q.item;
    var accepted = [item.answer].concat(item.accept || []);
    var head = item.parts
      ? '<p class="zl-prompt">Which character is built from these parts? Write it from memory — no options, no pinyin.</p>' +
        '<div class="zl-parts">' + item.parts.map(function (p) { return '<span lang="zh-CN">' + esc(p) + '</span>'; }).join('<i>+</i>') + '</div>'
      : '<p class="zl-prompt">Write the character for this word.</p>' +
        '<div class="zl-q zl-q--sent"><b>' + esc(item.pinyin) + '</b></div>' +
        '<p class="zl-prompt">' + esc(item.en || "") + '</p>';
    host.innerHTML = qHeader(q) + head +
      '<div class="zl-row" style="margin-top:10px">' +
        '<input class="zl-input zl-input--zh" id="hz-in" type="text" lang="zh-CN" autocomplete="off" autocapitalize="off" spellcheck="false" placeholder="Type the character" aria-label="Character answer">' +
        '<button class="zl-btn zl-btn--primary" id="hz-check" type="button">Check</button>' +
      '</div>' +
      '<div class="zl-pad zl-pad--sm"><div class="zl-pad__bg"></div><canvas id="hz-canvas"></canvas><span class="zl-pad__hint">or write it with your finger</span></div>' +
      '<div class="zl-row"><button class="zl-btn zl-btn--sm" id="hz-clear" type="button">Clear pad</button>' +
      '<span class="zl__spacer"></span><button class="zl-btn zl-btn--sm" id="hz-show" type="button">Show answer</button></div>' +
      '<div id="hz-out"></div>';
    var input = $("#hz-in", host), out = $("#hz-out", host), done = false;
    var strokes = [];
    var pad = attachPad($("#hz-canvas", host), strokes);
    $("#hz-clear", host).addEventListener("click", function () { strokes.length = 0; pad.redraw(); });

    function finish(correct, extra) {
      if (done) return;
      done = true;
      var fb = document.createElement("div");
      fb.innerHTML = feedbackHTML(correct, item.why || "", extra || "");
      out.appendChild(fb.firstChild);
      input.disabled = true;
      $("#hz-check", host).disabled = true;
      $("#hz-show", host).disabled = true;
      hooks.onAnswer && hooks.onAnswer(correct);
      if (hooks.onNext) nextButton(host, hooks, hooks.nextLabel);
    }

    function check() {
      if (done) return;
      var val = String(input.value || "").replace(/\s+/g, "");
      if (!val) { toast("Type the character, or use Show answer."); return; }
      finish(accepted.indexOf(val) >= 0,
        '<p class="zl-zh" lang="zh-CN">' + esc(item.answer) + '</p><p>' + esc(item.pinyin) + ' — ' + esc(item.en || "") + '</p>');
    }
    $("#hz-check", host).addEventListener("click", check);
    input.addEventListener("keydown", function (e) { if (e.key === "Enter") check(); });
    $("#hz-show", host).addEventListener("click", function () {
      if (done) return;
      var box = document.createElement("div");
      box.className = "zl-feedback";
      box.innerHTML = '<strong>Answer</strong><p class="zl-zh" lang="zh-CN">' + esc(item.answer) + '</p>' +
        '<p>' + esc(item.pinyin) + ' — ' + esc(item.en || "") + '</p>' +
        '<div class="zl-row"><button class="zl-btn zl-btn--primary zl-btn--sm" type="button" id="hz-hit">I wrote it correctly</button>' +
        '<button class="zl-btn zl-btn--sm" type="button" id="hz-miss">I missed it</button></div>';
      out.appendChild(box);
      $("#hz-hit", box).addEventListener("click", function () {
        finish(true); box.remove();
      });
      $("#hz-miss", box).addEventListener("click", function () {
        finish(false); box.remove();
      });
    });
  }

  /* ------------------------------------------------------------- error hunting */
  function practiceIndex(kind) {
    var pool = kind === "fix" ? D.fixPool : D.buildPool;
    var scopes = [];
    pool.forEach(function (it) { if (it.scope && scopes.indexOf(it.scope) < 0) scopes.push(it.scope); });
    var title = kind === "fix" ? "Find the mistake" : "Build the sentence";
    var lead = kind === "fix"
      ? "Every sentence has one wrong word or two words in the wrong order. Pick a lesson band, or run the whole bank."
      : "Put the chunks in order to build a full sentence. Each one practises a grammar point, and the answer line explains it.";
    var html = '<p class="zl-eyebrow">' + esc(title) + '</p>' +
      '<h1>' + (kind === "fix" ? "Find the mistake" : "Build the sentence") + '</h1>' +
      '<p>' + esc(lead) + '</p>' +
      fullExamCard('Full-book exam · every question type from every lesson') +
      '<div class="zl-grid">';
    scopes.forEach(function (sc) {
      var n = pool.filter(function (it) { return it.scope === sc; }).length;
      html += '<a class="zl-card zl-card--link" href="#/exam/' + kind + '/' + encodeURIComponent(sc) + '">' +
        '<h3>' + esc(sc) + '</h3><p>' + n + ' sentences</p>' +
        '<div class="zl-card__meta"><span class="zl-pill">' + n + ' sentences</span></div></a>';
    });
    html += '<a class="zl-card zl-card--link" href="#/exam/' + kind + '/all">' +
      '<h3>Whole bank</h3><p>All ' + pool.length + ' sentences in one long run.</p>' +
      '<div class="zl-card__meta"><span class="zl-pill">' + pool.length + ' sentences</span></div></a>';
    html += '</div><div class="zl-row"><a class="zl-btn" href="#/exam">Menu</a></div>';
    body.innerHTML = html;
  }

  function startFix(scope) {
    if (!scope) { practiceIndex("fix"); return; }
    scope = decodeURIComponent(scope);
    var pool = scope === "all" ? D.fixPool.slice() : D.fixPool.filter(function (it) { return it.scope === scope; });
    if (!pool.length) pool = D.fixPool.slice();
    S.fix = {
      queue: pool.map(function (it) { return { kind: "fix", item: it, part: it.exam || "Find the mistake", hint: it.scope || "" }; }),
      i: 0, right: 0, scope: scope
    };
    renderFix();
  }
  function renderFix() {
    var s = S.fix;
    if (s.i >= s.queue.length) return renderPracticeResult("fix");
    var q = s.queue[s.i];
    var pct = Math.round((s.i / s.queue.length) * 100);
    body.innerHTML =
      '<p class="zl-eyebrow">Find the mistake</p>' +
      '<h1>' + (s.i + 1) + ' of ' + s.queue.length + '</h1>' +
      '<div class="zl-progress"><i style="width:' + pct + '%"></i></div>' +
      '<div class="zl-card" id="zl-q"></div>';
    mountQuestion($("#zl-q", body), q, {
      nextLabel: "Next sentence",
      onAnswer: function (c) { if (c) s.right++; },
      onNext: function () { s.i++; renderFix(); },
    });
  }

  function startBuild(scope) {
    if (!scope) { practiceIndex("build"); return; }
    scope = decodeURIComponent(scope);
    var pool = scope === "all" ? D.buildPool.slice() : D.buildPool.filter(function (it) { return it.scope === scope; });
    if (!pool.length) pool = D.buildPool.slice();
    S.build = {
      queue: pool.map(function (it) { return { kind: "build", item: it, part: it.exam || "Build the sentence", hint: (it.scope || "") + (it.focus ? " · " + it.focus : "") }; }),
      i: 0, right: 0, scope: scope
    };
    renderBuild();
  }
  function renderBuild() {
    var s = S.build;
    if (s.i >= s.queue.length) return renderPracticeResult("build");
    var q = s.queue[s.i];
    var pct = Math.round((s.i / s.queue.length) * 100);
    body.innerHTML =
      '<p class="zl-eyebrow">Build the sentence</p>' +
      '<h1>' + (s.i + 1) + ' of ' + s.queue.length + '</h1>' +
      '<div class="zl-progress"><i style="width:' + pct + '%"></i></div>' +
      '<div class="zl-card" id="zl-q"></div>';
    mountQuestion($("#zl-q", body), q, {
      nextLabel: "Next sentence",
      onAnswer: function (c) { if (c) s.right++; },
      onNext: function () { s.i++; renderBuild(); },
    });
  }

  function renderPracticeResult(kind) {
    var s = S[kind];
    var pct = Math.round((s.right / s.queue.length) * 100);
    body.innerHTML =
      '<p class="zl-eyebrow">Result</p>' +
      '<h1>' + pct + '% correct</h1>' +
      '<div class="zl-card"><div class="zl-score"><strong>' + s.right + '/' + s.queue.length + '</strong><span>sentences</span></div>' +
      '<p>' + (pct >= 85 ? "Very solid — go on to the mock exams." : pct >= 60 ? "Good base. Run it once more, then take a mock exam." : "Read the explanations again, then repeat the set.") + '</p></div>' +
      '<div class="zl-row">' +
        '<a class="zl-btn zl-btn--primary" href="#/exam/' + kind + '/' + encodeURIComponent(s.scope || "all") + '">Again</a>' +
        '<a class="zl-btn" href="#/exam/' + kind + '">Another band</a>' +
        '<a class="zl-btn" href="#/exam">Menu</a>' +
        '<a class="zl-btn" href="#/exam/tests">Mock exams</a>' +
      '</div>';
  }

  /* -------------------------------------------------------------- grammar lab */
  var K_GRAM = "zi-lab-grammar";
  var GRAM_KINDS = [
    ["mc", "Multiple choice"],
    ["fill", "Fill in the blank"],
    ["fix", "Find the mistake"],
    ["build", "Build the sentence"],
    ["tf", "True or false"],
    ["pick", "Pick the correct sentence"],
  ];
  var GRAM_LABEL = {};
  GRAM_KINDS.forEach(function (k) { GRAM_LABEL[k[0]] = k[1]; });

  function grammarPoints() { return D.grammarLab || []; }
  function grammarPoint(id) {
    var found = null;
    grammarPoints().forEach(function (p) { if (p.id === id) found = p; });
    return found;
  }
  function bare(s) {
    var t = normPinyin(s);
    if (t.normalize) t = t.normalize("NFD").replace(/[\u0300-\u036f]/g, "");
    return t.replace(/[^a-z]/g, "");
  }
  function bestPill(h) {
    if (!h) return "";
    return '<span class="zl-pill ' + (h.best >= 85 ? "zl-pill--good" : h.best >= 60 ? "zl-pill--mid" : "zl-pill--low") + '">best ' + h.best + '%</span>';
  }

  function renderGrammarIndex() {
    var pts = grammarPoints();
    if (!pts.length) { renderHome(); return; }
    var hist = read(K_GRAM, {});
    var total = 0;
    pts.forEach(function (p) { total += p.items.length; });
    var html = '<p class="zl-eyebrow">Grammar Lab</p>' +
      '<h1>Grammar lessons and drills</h1>' +
      '<p>' + pts.length + ' grammar lessons and ' + total + ' drills — one grammar point for every lesson of the book, Lesson 1 to Lesson 28. Every lesson opens with a full explanation, a structure box, the mistakes learners really make and worked examples with pinyin. Below that you get at least 100 drills in six shapes: multiple choice, typed blanks, error hunting, sentence building, true or false, and picking the correct sentence.</p>' +
      '<p>Pick a lesson, read the explanation first, then run the mixed set. When a lesson feels easy, run all of its drills or take the whole-book mixed set.</p>' +
      '<div class="zl-grid">' +
        '<a class="zl-card zl-card--link zl-card--hero" href="#/exam/grammar/all/mix"><h3>All lessons mixed</h3>' +
        '<p>30 drills drawn from every grammar lesson, all six question types.</p>' +
        '<div class="zl-card__meta"><span class="zl-pill">30 questions</span>' + bestPill(hist["all|mix"]) + '</div></a>' +
      '</div>' +
      '<div class="zl-grid">';
    pts.forEach(function (p) {
      html += '<a class="zl-card zl-card--link" href="#/exam/grammar/' + esc(p.id) + '">' +
        '<h3>' + esc(p.title) + '</h3>' +
        '<p class="zl-card__zh" lang="zh-CN">' + esc(p.chinese) + '</p>' +
        '<p>' + esc(p.structure) + '</p>' +
        '<div class="zl-card__meta"><span class="zl-pill">' + p.items.length + ' drills</span>' +
        '<span class="zl-pill">' + esc(p.scope) + '</span>' + bestPill(hist[p.id + "|mix"]) + '</div></a>';
    });
    html += '</div><div class="zl-row"><a class="zl-btn" href="#/exam">Menu</a></div>';
    body.innerHTML = html;
  }

  function renderGrammarLesson(id) {
    id = decodeURIComponent(id);
    if (id === "all") { startGrammar("all", "mix"); return; }
    var p = grammarPoint(id);
    if (!p) { renderGrammarIndex(); return; }
    var hist = read(K_GRAM, {});
    var examples = p.examples.map(function (e) {
      return '<div class="zl-mistake"><span class="zl-zh" lang="zh-CN">' + esc(e.zh) + '</span>' +
        '<small>' + esc(e.pinyin) + '</small><small>' + esc(e.en) + '</small></div>';
    }).join("");
    var mistakes = p.mistakes.map(function (m) {
      return '<div class="zl-mistake">' +
        '<span class="zl-zh" lang="zh-CN"><span class="zl-x">✗</span> ' + esc(m.wrong) + '</span>' +
        '<span class="zl-zh" lang="zh-CN"><span class="zl-v">✓</span> ' + esc(m.right) + '</span>' +
        '<small>' + esc(m.why) + '</small></div>';
    }).join("");
    var kinds = GRAM_KINDS.map(function (k) {
      var n = (p.counts || {})[k[0]] || 0;
      if (!n) return "";
      return '<a class="zl-btn" href="#/exam/grammar/' + esc(p.id) + '/' + k[0] + '">' + esc(k[1]) + ' · ' + n + '</a>';
    }).join("");
    body.innerHTML =
      '<p class="zl-eyebrow">' + esc(p.book) + ' · ' + esc(p.scope) + ' · Grammar</p>' +
      '<h1>' + esc(p.title) + '</h1>' +
      '<p class="zl-card__zh" lang="zh-CN">' + esc(p.chinese) + '</p>' +
      '<div class="zl-card">' +
        '<p class="zl-struct" lang="zh-CN">' + esc(p.structure) + '</p>' +
        '<p>' + esc(p.summary) + '</p>' +
        '<p>' + esc(p.explanation) + '</p>' +
        '<ul class="zl-list">' + p.tips.map(function (t) { return '<li>' + esc(t) + '</li>'; }).join("") + '</ul>' +
      '</div>' +
      '<div class="zl-card"><h3>Examples</h3>' + examples + '</div>' +
      '<div class="zl-card"><h3>Common mistakes</h3>' + mistakes + '</div>' +
      '<div class="zl-card zl-card--hero"><h3>Practice · ' + p.items.length + ' drills</h3>' +
        '<p>Mixed sets pull every question type in turn. The single-type buttons drill one skill at a time.</p>' +
        '<div class="zl-row" style="margin-top:12px">' +
          '<a class="zl-btn zl-btn--primary" href="#/exam/grammar/' + esc(p.id) + '/mix">Mixed · 20 questions</a>' +
          '<a class="zl-btn" href="#/exam/grammar/' + esc(p.id) + '/all">All ' + p.items.length + ' drills</a>' +
          bestPill(hist[p.id + "|mix"]) +
        '</div>' +
        '<div class="zl-row" style="margin-top:10px">' + kinds + '</div>' +
      '</div>' +
      '<div class="zl-row"><a class="zl-btn zl-btn--sm" href="#/exam/grammar">All grammar lessons</a>' +
      '<a class="zl-btn zl-btn--sm" href="#/exam">Menu</a></div>';
  }

  function mixedDrills(pool, n) {
    var by = {};
    pool.forEach(function (x) { (by[x.it.kind] = by[x.it.kind] || []).push(x); });
    var kinds = Object.keys(by);
    kinds.forEach(function (k) { by[k] = shuffle(by[k]); });
    var out = [], guard = 0;
    while (out.length < n && guard < 400) {
      guard++;
      var added = false;
      for (var i = 0; i < kinds.length && out.length < n; i++) {
        if (by[kinds[i]].length) { out.push(by[kinds[i]].pop()); added = true; }
      }
      if (!added) break;
    }
    return shuffle(out);
  }

  function startGrammar(id, mode) {
    id = decodeURIComponent(id || "all");
    mode = mode || "mix";
    var pool = [];
    if (id === "all") {
      grammarPoints().forEach(function (p) {
        p.items.forEach(function (it) { pool.push({ it: it, point: p }); });
      });
    } else {
      var p = grammarPoint(id);
      if (!p) { renderGrammarIndex(); return; }
      p.items.forEach(function (it) { pool.push({ it: it, point: p }); });
    }
    var queue;
    if (mode === "all") queue = pool.slice();
    else if (mode === "mix") queue = mixedDrills(pool, id === "all" ? 30 : 20);
    else queue = pool.filter(function (x) { return x.it.kind === mode; });
    if (!queue.length) { toast("No drills of that kind here."); renderGrammarIndex(); return; }
    S.gram = { id: id, mode: mode, queue: queue, i: 0, right: 0, wrong: [] };
    renderGrammarQ();
  }

  function grammarHint(it) {
    var en = it.en || "";
    if (it.kind === "pick") return "";
    if (it.kind === "build") return it.focus || "";
    if (it.kind === "mc") return "Choose the word that fits the blank." + (en ? " Meaning: " + en : "");
    if (it.kind === "fill") return "Type the missing word." + (en ? " Meaning: " + en : "");
    return en ? "Meaning: " + en : "";
  }

  function renderGrammarQ() {
    var s = S.gram;
    if (!s) { renderGrammarIndex(); return; }
    if (s.i >= s.queue.length) return renderGrammarResult();
    var x = s.queue[s.i];
    var pct = Math.round((s.i / s.queue.length) * 100);
    body.innerHTML =
      '<p class="zl-eyebrow">' + esc(x.point.title) + ' · ' + esc(x.point.scope) + '</p>' +
      '<h1>Question ' + (s.i + 1) + ' of ' + s.queue.length + '</h1>' +
      '<div class="zl-progress"><i style="width:' + pct + '%"></i></div>' +
      '<div class="zl-card" id="zl-q"></div>' +
      '<div class="zl-row" style="margin-top:12px">' +
      (s.id === "all" ? "" : '<a class="zl-btn zl-btn--sm" href="#/exam/grammar/' + esc(s.id) + '">Back to the lesson</a>') +
      '<a class="zl-btn zl-btn--sm" href="#/exam/grammar">All grammar lessons</a></div>';
    mountQuestion($("#zl-q", body), {
      kind: x.it.kind, item: x.it,
      part: GRAM_LABEL[x.it.kind] || "Grammar",
      hint: grammarHint(x.it),
    }, {
      nextLabel: s.i + 1 === s.queue.length ? "See my result" : "Next question",
      onAnswer: function (c) { if (c) s.right++; else s.wrong.push(x.it); },
      onNext: function () { s.i++; renderGrammarQ(); },
    });
  }

  function drillText(it) {
    if (it.kind === "build") return it.answer;
    if (it.kind === "fix") {
      var t = it.tokens.slice();
      t[it.wrong] = it.fixes[it.answer];
      return t.join("");
    }
    if (it.kind === "tf" || it.kind === "pick") return it.kind === "pick" ? it.options[it.answer] : it.zh;
    return String(it.zh || "").replace(/___/g, it.kind === "fill" ? it.answer : (it.options || [])[it.answer]);
  }

  function renderGrammarResult() {
    var s = S.gram;
    var pct = Math.round((s.right / s.queue.length) * 100);
    var key = s.id + "|" + s.mode;
    var hist = read(K_GRAM, {});
    var prev = hist[key];
    hist[key] = { best: prev ? Math.max(prev.best, pct) : pct, last: pct };
    write(K_GRAM, hist);
    var missed = s.wrong.slice(0, 8).map(function (it) {
      return '<div class="zl-mistake"><span class="zl-zh" lang="zh-CN">' + esc(drillText(it)) + '</span>' +
        (it.en ? '<small>' + esc(it.en) + '</small>' : "") + '</div>';
    }).join("");
    var back = s.id === "all" ? "#/exam/grammar" : "#/exam/grammar/" + encodeURIComponent(s.id);
    body.innerHTML =
      '<p class="zl-eyebrow">Result</p>' +
      '<h1>' + pct + '% correct</h1>' +
      '<div class="zl-card">' +
        '<div class="zl-score"><strong>' + s.right + '/' + s.queue.length + '</strong><span>drills</span></div>' +
        '<p>' + (pct >= 85 ? "Very solid — try all the drills of this lesson or move to the next grammar point." :
          pct >= 60 ? "Good base. Re-read the mistakes table, then run the set again." :
          "Read the lesson page again — the examples and tips carry the rule — then repeat the mixed set.") + '</p>' +
      '</div>' +
      (missed ? '<div class="zl-card"><h3>To review</h3>' + missed + '</div>' : "") +
      '<div class="zl-row">' +
        '<a class="zl-btn zl-btn--primary" href="#/exam/grammar/' + esc(s.id) + '/' + esc(s.mode) + '">Again</a>' +
        '<a class="zl-btn" href="' + esc(back) + '">The lesson</a>' +
        '<a class="zl-btn" href="#/exam/grammar">All grammar lessons</a>' +
        '<a class="zl-btn" href="#/exam">Menu</a>' +
      '</div>';
  }

  function mountFill(host, q, hooks) {
    var item = q.item;
    var accepted = (item.accept || []).map(bare).filter(function (x) { return x; });
    host.innerHTML = qHeader(q) +
      '<div class="zl-q zl-q--sent" lang="zh-CN">' + esc(item.zh).replace(/___/g, '<span class="zl-blank"></span>') + '</div>' +
      '<div class="zl-row" style="margin-top:10px">' +
        '<input class="zl-input zl-input--zh" id="fl-in" type="text" lang="zh-CN" autocomplete="off" autocapitalize="off" spellcheck="false" placeholder="Type the word" aria-label="Missing word">' +
        '<button class="zl-btn zl-btn--primary" id="fl-check" type="button">Check</button>' +
      '</div>' +
      '<p class="zl-hintline">Type the Chinese word. Pinyin (shi or shì) is accepted as well.</p>' +
      '<div id="fl-out"></div>';
    var input = $("#fl-in", host), out = $("#fl-out", host), done = false;
    function submit() {
      if (done) return;
      var raw = String(input.value || "").trim();
      if (!raw) { toast("Type the missing word first."); return; }
      done = true;
      var typed = raw.replace(/\s+/g, "");
      var correct = typed === item.answer || accepted.indexOf(bare(raw)) >= 0;
      var extra = '<p class="zl-zh" lang="zh-CN">' + esc(String(item.zh).replace(/___/g, item.answer)) + '</p>' +
        '<p>The missing word is <b>' + esc(item.answer) + '</b>.</p>';
      var fb = document.createElement("div");
      fb.innerHTML = feedbackHTML(correct, item.why || "", extra);
      out.appendChild(fb.firstChild);
      input.disabled = true;
      $("#fl-check", host).disabled = true;
      hooks.onAnswer && hooks.onAnswer(correct);
      if (hooks.onNext) nextButton(host, hooks, hooks.nextLabel);
    }
    $("#fl-check", host).addEventListener("click", submit);
    input.addEventListener("keydown", function (e) { if (e.key === "Enter") submit(); });
  }

  function mountTf(host, q, hooks) {
    var item = q.item;
    host.innerHTML = qHeader(q) +
      '<div class="zl-q zl-q--sent zl-zh" lang="zh-CN">' + esc(item.zh) + '</div>' +
      '<div class="zl-options"></div>';
    var box = $(".zl-options", host);
    var want = item.ok ? 0 : 1;
    ["Correct ✓", "There is a mistake ✗"].forEach(function (label, idx) {
      var b = document.createElement("button");
      b.className = "zl-opt";
      b.type = "button";
      b.innerHTML = '<b>' + "AB".charAt(idx) + '</b><span>' + esc(label) + '</span>';
      b.addEventListener("click", function () {
        if (box.dataset.done) return;
        box.dataset.done = "1";
        var correct = idx === want;
        $$(".zl-opt", box).forEach(function (x, k) {
          x.disabled = true;
          if (k === want) x.classList.add("is-right");
          if (k === idx && !correct) x.classList.add("is-wrong");
        });
        var extra = item.ok ? "" : '<p class="zl-zh" lang="zh-CN">' + esc(item.fix) + '</p>';
        var fb = document.createElement("div");
        fb.innerHTML = feedbackHTML(correct, item.why || "", extra);
        host.appendChild(fb.firstChild);
        hooks.onAnswer && hooks.onAnswer(correct);
        if (hooks.onNext) nextButton(host, hooks, hooks.nextLabel);
      });
      box.appendChild(b);
    });
  }

  function mountPick(host, q, hooks) {
    var item = q.item;
    host.innerHTML = qHeader(q) +
      '<p class="zl-prompt">' + esc(item.q || "Which sentence is written correctly?") + '</p>' +
      '<div class="zl-options"></div>';
    var box = $(".zl-options", host);
    optionButtons(box, item, true, function (idx) {
      var correct = idx === item.answer;
      markOptions(box, item, idx);
      var fb = document.createElement("div");
      fb.innerHTML = feedbackHTML(correct, item.why || "",
        '<p class="zl-zh" lang="zh-CN">' + esc(item.options[item.answer]) + '</p>');
      host.appendChild(fb.firstChild);
      hooks.onAnswer && hooks.onAnswer(correct);
      if (hooks.onNext) nextButton(host, hooks, hooks.nextLabel);
    });
  }

  /* --------------------------------------------------- measure / collocation */
  var K_MEAS = "zi-lab-measure";

  function measureTopics() { return D.measureLab || []; }
  function measureTopic(id) {
    var found = null;
    measureTopics().forEach(function (p) { if (p.id === id) found = p; });
    return found;
  }
  function measureGroupLabel(g) { return g === "measure" ? "Measure words" : "Collocations"; }
  function measureTableHTML(p) {
    return '<div class="zl-mwtable">' + (p.table || []).map(function (r) {
      return '<div class="zl-mwrow"><b lang="zh-CN">' + esc(r.head) + '</b><span>' + esc(r.body) + '</span></div>';
    }).join("") + '</div>';
  }

  function renderMeasureIndex() {
    var ts = measureTopics();
    if (!ts.length) { renderHome(); return; }
    var hist = read(K_MEAS, {});
    var total = 0;
    ts.forEach(function (t) { total += t.items.length; });
    var html = '<p class="zl-eyebrow">Measure &amp; Collocation Lab</p>' +
      '<h1>Measure words and essential collocations</h1>' +
      '<p>' + ts.length + ' topics and ' + total + ' drills. Every topic opens with the rule, a table of words to memorise, worked examples and the mistakes learners really make. Below that you get at least 100 drills in six shapes: multiple choice, typed blanks, error hunting, sentence building, true or false, and picking the correct sentence.</p>' +
      '<p>Measure words are drilled together with the nouns they count and the verb phrases that go with them: 打电话, 看电视, 看书, 打篮球, 踢足球, 去学校, 跟朋友聊天儿, 1.80米 = 一米八.</p>' +
      '<div class="zl-grid">' +
        '<a class="zl-card zl-card--link zl-card--hero" href="#/exam/measure/all/mix"><h3>All topics mixed</h3>' +
        '<p>30 drills drawn from every measure-word and collocation topic, all six question types.</p>' +
        '<div class="zl-card__meta"><span class="zl-pill">30 questions</span>' + bestPill(hist["all|mix"]) + '</div></a>' +
      '</div>';
    function group(key, heading, sub) {
      var list = ts.filter(function (t) { return t.group === key; });
      if (!list.length) return "";
      var out = '<h2>' + heading + '</h2><p>' + esc(sub) + '</p><div class="zl-grid">';
      list.forEach(function (t) {
        out += '<a class="zl-card zl-card--link" href="#/exam/measure/' + esc(t.id) + '">' +
          '<h3>' + esc(t.title) + '</h3>' +
          '<p class="zl-card__zh" lang="zh-CN">' + esc(t.chinese) + '</p>' +
          '<p>' + esc(t.summary) + '</p>' +
          '<div class="zl-card__meta"><span class="zl-pill">' + t.items.length + ' drills</span>' +
          '<span class="zl-pill">' + esc(t.scope) + '</span>' + bestPill(hist[t.id + "|mix"]) + '</div></a>';
      });
      return out + '</div>';
    }
    html += group("measure", "Measure words",
      "Count people, things, machines, clothes, food, events, height, length, weight and price.");
    html += group("collocation", "Essential collocations",
      "Everyday actions, sports with hands and feet, going to a place, and talking with people.");
    html += '<div class="zl-row"><a class="zl-btn" href="#/exam">Menu</a></div>';
    body.innerHTML = html;
  }

  function renderMeasureLesson(id) {
    id = decodeURIComponent(id);
    if (id === "all") { startMeasure("all", "mix"); return; }
    var p = measureTopic(id);
    if (!p) { renderMeasureIndex(); return; }
    var hist = read(K_MEAS, {});
    var examples = p.examples.map(function (e) {
      return '<div class="zl-mistake"><span class="zl-zh" lang="zh-CN">' + esc(e.zh) + '</span>' +
        '<small>' + esc(e.pinyin) + '</small><small>' + esc(e.en) + '</small></div>';
    }).join("");
    var mistakes = p.mistakes.map(function (m) {
      return '<div class="zl-mistake">' +
        '<span class="zl-zh" lang="zh-CN"><span class="zl-x">✗</span> ' + esc(m.wrong) + '</span>' +
        '<span class="zl-zh" lang="zh-CN"><span class="zl-v">✓</span> ' + esc(m.right) + '</span>' +
        '<small>' + esc(m.why) + '</small></div>';
    }).join("");
    var kinds = GRAM_KINDS.map(function (k) {
      var n = (p.counts || {})[k[0]] || 0;
      if (!n) return "";
      return '<a class="zl-btn" href="#/exam/measure/' + esc(p.id) + '/' + k[0] + '">' + esc(k[1]) + ' · ' + n + '</a>';
    }).join("");
    body.innerHTML =
      '<p class="zl-eyebrow">' + esc(measureGroupLabel(p.group)) + ' · ' + esc(p.scope) + '</p>' +
      '<h1>' + esc(p.title) + '</h1>' +
      '<p class="zl-card__zh" lang="zh-CN">' + esc(p.chinese) + '</p>' +
      '<div class="zl-card">' +
        '<p class="zl-struct" lang="zh-CN">' + esc(p.rule) + '</p>' +
        '<p>' + esc(p.summary) + '</p>' +
        '<p>' + esc(p.explanation) + '</p>' +
        '<ul class="zl-list">' + p.tips.map(function (t) { return '<li>' + esc(t) + '</li>'; }).join("") + '</ul>' +
      '</div>' +
      '<div class="zl-card"><h3>' + esc(p.tableTitle || "Words to memorise") + '</h3>' + measureTableHTML(p) + '</div>' +
      '<div class="zl-card"><h3>Examples</h3>' + examples + '</div>' +
      '<div class="zl-card"><h3>Common mistakes</h3>' + mistakes + '</div>' +
      '<div class="zl-card zl-card--hero"><h3>Practice · ' + p.items.length + ' drills</h3>' +
        '<p>Mixed sets pull every question type in turn. The single-type buttons drill one skill at a time.</p>' +
        '<div class="zl-row" style="margin-top:12px">' +
          '<a class="zl-btn zl-btn--primary" href="#/exam/measure/' + esc(p.id) + '/mix">Mixed · 20 questions</a>' +
          '<a class="zl-btn" href="#/exam/measure/' + esc(p.id) + '/all">All ' + p.items.length + ' drills</a>' +
          bestPill(hist[p.id + "|mix"]) +
        '</div>' +
        '<div class="zl-row" style="margin-top:10px">' + kinds + '</div>' +
      '</div>' +
      '<div class="zl-row"><a class="zl-btn zl-btn--sm" href="#/exam/measure">All topics</a>' +
      '<a class="zl-btn zl-btn--sm" href="#/exam">Menu</a></div>';
  }

  function startMeasure(id, mode) {
    id = decodeURIComponent(id || "all");
    mode = mode || "mix";
    var pool = [];
    if (id === "all") {
      measureTopics().forEach(function (p) {
        p.items.forEach(function (it) { pool.push({ it: it, point: p }); });
      });
    } else {
      var p = measureTopic(id);
      if (!p) { renderMeasureIndex(); return; }
      p.items.forEach(function (it) { pool.push({ it: it, point: p }); });
    }
    var queue;
    if (mode === "all") queue = pool.slice();
    else if (mode === "mix") queue = mixedDrills(pool, id === "all" ? 30 : 20);
    else queue = pool.filter(function (x) { return x.it.kind === mode; });
    if (!queue.length) { toast("No drills of that kind here."); renderMeasureIndex(); return; }
    S.meas = { id: id, mode: mode, queue: queue, i: 0, right: 0, wrong: [] };
    renderMeasureQ();
  }

  function measureHint(it, p) {
    var en = it.en || "";
    if (it.kind === "pick") return "";
    if (it.kind === "build") return it.focus || "";
    var mw = p.group === "measure";
    if (it.kind === "mc") {
      return (mw ? "Choose the measure word that fits the blank." : "Choose the word that completes the phrase.") +
        (en ? " Meaning: " + en : "");
    }
    if (it.kind === "fill") {
      return (mw ? "Type the missing measure word." : "Type the missing word or phrase.") +
        (en ? " Meaning: " + en : "");
    }
    return en ? "Meaning: " + en : "";
  }

  function renderMeasureQ() {
    var s = S.meas;
    if (!s) { renderMeasureIndex(); return; }
    if (s.i >= s.queue.length) return renderMeasureResult();
    var x = s.queue[s.i];
    var pct = Math.round((s.i / s.queue.length) * 100);
    body.innerHTML =
      '<p class="zl-eyebrow">' + esc(x.point.title) + ' · ' + esc(x.point.scope) + '</p>' +
      '<h1>Question ' + (s.i + 1) + ' of ' + s.queue.length + '</h1>' +
      '<div class="zl-progress"><i style="width:' + pct + '%"></i></div>' +
      '<div class="zl-card" id="zl-q"></div>' +
      '<div class="zl-row" style="margin-top:12px">' +
      (s.id === "all" ? "" : '<a class="zl-btn zl-btn--sm" href="#/exam/measure/' + esc(s.id) + '">Back to the topic</a>') +
      '<a class="zl-btn zl-btn--sm" href="#/exam/measure">All topics</a></div>';
    mountQuestion($("#zl-q", body), {
      kind: x.it.kind, item: x.it,
      part: measureGroupLabel(x.point.group),
      hint: measureHint(x.it, x.point),
    }, {
      nextLabel: s.i + 1 === s.queue.length ? "See my result" : "Next question",
      onAnswer: function (c) { if (c) s.right++; else s.wrong.push(x.it); },
      onNext: function () { s.i++; renderMeasureQ(); },
    });
  }

  function renderMeasureResult() {
    var s = S.meas;
    var pct = Math.round((s.right / s.queue.length) * 100);
    var key = s.id + "|" + s.mode;
    var hist = read(K_MEAS, {});
    var prev = hist[key];
    hist[key] = { best: prev ? Math.max(prev.best, pct) : pct, last: pct };
    write(K_MEAS, hist);
    var missed = s.wrong.slice(0, 8).map(function (it) {
      return '<div class="zl-mistake"><span class="zl-zh" lang="zh-CN">' + esc(drillText(it)) + '</span>' +
        (it.en ? '<small>' + esc(it.en) + '</small>' : "") + '</div>';
    }).join("");
    var back = s.id === "all" ? "#/exam/measure" : "#/exam/measure/" + encodeURIComponent(s.id);
    body.innerHTML =
      '<p class="zl-eyebrow">Result</p>' +
      '<h1>' + pct + '% correct</h1>' +
      '<div class="zl-card">' +
        '<div class="zl-score"><strong>' + s.right + '/' + s.queue.length + '</strong><span>drills</span></div>' +
        '<p>' + (pct >= 85 ? "Very solid — try all the drills of this topic or move to the next one." :
          pct >= 60 ? "Good base. Re-read the table and the mistakes, then run the set again." :
          "Read the topic page again — the table, examples and tips carry the rule — then repeat the mixed set.") + '</p>' +
      '</div>' +
      (missed ? '<div class="zl-card"><h3>To review</h3>' + missed + '</div>' : "") +
      '<div class="zl-row">' +
        '<a class="zl-btn zl-btn--primary" href="#/exam/measure/' + esc(s.id) + '/' + esc(s.mode) + '">Again</a>' +
        '<a class="zl-btn" href="' + esc(back) + '">The topic</a>' +
        '<a class="zl-btn" href="#/exam/measure">All topics</a>' +
        '<a class="zl-btn" href="#/exam">Menu</a>' +
      '</div>';
  }

  /* -------------------------------------------------------------------- exams */
  function extraExam(id) {
    var found = null;
    (D.extraExams || []).forEach(function (e) { if (e.id === id) found = e; });
    return found;
  }

  function extraExamCard(id, heading, sub) {
    var ex = extraExam(id);
    if (!ex) return "";
    var total = flattenExam(ex).length;
    return '<a class="zl-card zl-card--link zl-card--hero" href="#/exam/test/' + ex.id + '">' +
      '<h3>' + esc(heading) + '</h3>' +
      '<p>' + esc(sub) + '</p>' +
      '<div class="zl-card__meta"><span class="zl-pill">' + total + ' questions</span>' +
      '<span class="zl-pill">Lessons 1–28</span><span class="zl-pill">' + ex.minutes + ' min</span></div></a>';
  }

  function fullExamCard(sub) {
    return extraExamCard("full", "Full-book exam",
      sub || "Every question type — radicals, pinyin, characters, measure words, grammar, sentence building, mistakes, patterns, reading and listening — from all 28 lessons in one paper.");
  }

  function examCard(ex, hist, badge, cls) {
    var h = hist[ex.id];
    var total = flattenExam(ex).length;
    return '<a class="zl-card zl-card--link' + (cls ? " " + cls : "") + '" href="#/exam/test/' + ex.id + '">' +
      '<h3>' + esc(ex.title) + '</h3>' +
      '<p>' + esc(ex.scope) + ' · ' + ex.minutes + ' min</p>' +
      '<div class="zl-card__meta"><span class="zl-pill">' + total + ' questions</span>' +
      (badge ? '<span class="zl-pill">' + esc(badge) + '</span>' : "") +
      (h ? '<span class="zl-pill ' + (h.best >= 85 ? "zl-pill--good" : h.best >= 60 ? "zl-pill--mid" : "zl-pill--low") + '">best ' + h.best + '%</span>' : "") +
      '</div></a>';
  }

  function renderTests() {
    var hist = read(K_EXAM, {});
    var perPaper = D.exams.length ? flattenExam(D.exams[0]).length : 0;
    var extras = D.extraExams || [];
    var html = '<p class="zl-eyebrow">Mock exams</p><h1>' + D.exams.length + ' papers, ' + perPaper + ' questions each' + (extras.length ? ' + ' + extras.length + ' whole-book papers' : '') + '</h1>' +
      '<p>Every paper has ten parts: build characters from parts, write the pinyin, write the character from the pinyin, choose the measure word, choose the grammar word, build a sentence, find the mistake, build a sentence with a set pattern, read a story and answer, and listening. You see the explanation straight after each question.</p>';
    if (extras.length) {
      html += '<h2>Whole book</h2>' +
        '<p>These two papers take questions from every lesson (1–28) instead of one band: one covers all the question types, the other is reading only.</p><div class="zl-grid">';
      extras.forEach(function (ex) { html += examCard(ex, hist, "whole book", "zl-card--hero"); });
      html += '</div>';
    }
    html += '<h2>One paper per lesson band</h2><div class="zl-grid">';
    D.exams.forEach(function (ex) {
      html += examCard(ex, hist, "");
    });
    html += '</div>';
    body.innerHTML = html;
  }

  function flattenExam(ex) {
    var queue = [];
    ex.sections.forEach(function (sec) {
      var kind = sec.kind || "mc";
      sec.items.forEach(function (it) {
        queue.push({ kind: kind, item: it, part: sec.title, hint: sec.hint, passage: sec.passage || null });
      });
    });
    return queue;
  }

  function startExam(id) {
    var ex = null;
    D.exams.concat(D.extraExams || []).forEach(function (e) { if (e.id === id) ex = e; });
    if (!ex) { renderTests(); return; }
    S.exam = { exam: ex, queue: flattenExam(ex), i: 0, right: 0, wrong: [], startedAt: Date.now() };
    renderExamQ();
  }

  function renderExamQ() {
    cleanupPad();
    var s = S.exam;
    if (!s) { renderTests(); return; }
    if (s.i >= s.queue.length) return renderExamResult();
    var q = s.queue[s.i];
    var pct = Math.round((s.i / s.queue.length) * 100);
    var pass = "";
    if (q.passage) {
      pass = '<div class="zl-passage"><h2>' + esc(q.passage.title) + '</h2>' +
        q.passage.lines.map(function (l) { return '<p lang="zh-CN">' + esc(l.zh) + '</p><span class="zl-en">' + esc(l.en) + '</span>'; }).join("") +
        '</div>';
    }
    body.innerHTML =
      '<p class="zl-eyebrow">' + esc(s.exam.title) + ' · ' + esc(s.exam.scope) + '</p>' +
      '<h1>Question ' + (s.i + 1) + ' of ' + s.queue.length + '</h1>' +
      '<div class="zl-progress"><i style="width:' + pct + '%"></i></div>' +
      pass +
      '<div class="zl-card" id="zl-q"></div>';
    mountQuestion($("#zl-q", body), q, {
      nextLabel: s.i + 1 === s.queue.length ? "See my result" : "Next question",
      onAnswer: function (c) { if (c) s.right++; else s.wrong.push(q); },
      onNext: function () { s.i++; renderExamQ(); },
    });
  }

  function renderExamResult() {
    var s = S.exam;
    var total = s.queue.length;
    var pct = Math.round((s.right / total) * 100);
    var hist = read(K_EXAM, {});
    var prev = hist[s.exam.id];
    hist[s.exam.id] = { best: prev ? Math.max(prev.best, pct) : pct, last: pct, at: new Date().toISOString() };
    write(K_EXAM, hist);

    var byPart = {};
    s.queue.forEach(function (q) { byPart[q.part] = byPart[q.part] || { total: 0, wrong: 0 }; byPart[q.part].total++; });
    s.wrong.forEach(function (q) { byPart[q.part].wrong++; });

    var partsHTML = Object.keys(byPart).map(function (k) {
      var p = byPart[k];
      return '<li>' + esc(k) + ': ' + (p.total - p.wrong) + '/' + p.total + '</li>';
    }).join("");

    var wrongHTML = s.wrong.map(function (q) {
      var item = q.item, detail = "";
      if (q.kind === "mc" || q.kind === "read") detail = '<div class="zl-zh" lang="zh-CN">' + esc(String(item.zh || "").replace(/___/g, "____")) + '</div>';
      if (q.kind === "listen") detail = '<div class="zl-zh" lang="zh-CN">' + esc(item.audio) + '</div>';
      if (q.kind === "fix") detail = '<div class="zl-zh" lang="zh-CN">' + esc(item.tokens.join("")) + '</div>';
      if (q.kind === "radical") detail = item.options
        ? '<div class="zl-zh" lang="zh-CN">' + esc((item.parts ? item.parts.join(" + ") + " → " : item.char + " → ") + item.options[item.answer]) + '</div>'
        : '<div class="zl-zh" lang="zh-CN">' + esc(item.radical) + ' → ' + esc((item.accept || []).slice(0, 6).join(" ") + ((item.accept || []).length > 6 ? " …" : "")) + '</div>';
      if (q.kind === "pinyin") detail = '<div class="zl-zh" lang="zh-CN">' + esc(item.zh) + ' — ' + esc(item.answer) + '</div>';
      if (q.kind === "hanzi") detail = '<div class="zl-zh" lang="zh-CN">' + esc(item.answer) + ' <small>' + esc(item.pinyin) + '</small></div>';
      if (q.kind === "build") detail = '<div class="zl-zh" lang="zh-CN">' + esc(item.answer) + '</div>';
      return '<div class="zl-mistake">' + detail + '<small>' + esc(item.why || "") + '</small></div>';
    }).join("") || '<p>No mistakes — excellent.</p>';

    body.innerHTML =
      '<p class="zl-eyebrow">' + esc(s.exam.title) + ' · result</p>' +
      '<h1>' + (pct >= 85 ? "Strong work." : pct >= 60 ? "A good base." : "Review and retry.") + '</h1>' +
      '<div class="zl-card">' +
        '<div class="zl-score"><strong>' + pct + '%</strong><span>' + s.right + ' of ' + total + ' correct</span></div>' +
        '<p>Best score so far: ' + hist[s.exam.id].best + '%</p>' +
        '<ul class="zl-list">' + partsHTML + '</ul>' +
      '</div>' +
      '<div class="zl-card"><h3>What to review</h3>' + wrongHTML + '</div>' +
      '<div class="zl-row">' +
        '<a class="zl-btn zl-btn--primary" href="#/exam/test/' + esc(s.exam.id) + '">Take it again</a>' +
        '<a class="zl-btn" href="#/exam/tests">All papers</a>' +
        '<a class="zl-btn" href="#/exam">Menu</a>' +
      '</div>';
  }

  /* ------------------------------------------------------------------- stories */
  function renderStories() {
    var html = '<p class="zl-eyebrow">Stories</p><h1>Read with the words you know</h1>' +
      '<p>Each story only uses vocabulary up to its lesson, so you can read it without a dictionary.</p>' +
      extraExamCard("reading", "Reading exam, whole book",
        "Eight stories, one from every lesson band, with four questions each — a full reading paper across the whole book.") +
      '<div class="zl-grid">';
    D.stories.forEach(function (st) {
      html += '<a class="zl-card zl-card--link" href="#/exam/story/' + st.id + '">' +
        '<h3 lang="zh-CN">' + esc(st.title) + '</h3>' +
        '<p>' + esc(st.english) + ' · ' + esc(st.scope) + '</p>' +
        '<div class="zl-card__meta"><span class="zl-pill">' + st.lines.length + ' lines</span><span class="zl-pill">' + st.items.length + ' questions</span></div></a>';
    });
    html += '</div>';
    body.innerHTML = html;
  }

  function renderStory(id) {
    var st = null;
    D.stories.forEach(function (s) { if (s.id === id) st = s; });
    if (!st) { renderStories(); return; }
    body.innerHTML =
      '<p class="zl-eyebrow">Stories · ' + esc(st.scope) + '</p>' +
      '<h1 lang="zh-CN">' + esc(st.title) + '</h1>' +
      '<p>' + esc(st.english) + '</p>' +
      '<div class="zl-card">' +
        '<div class="zl-lines">' +
          st.lines.map(function (l) { return '<p lang="zh-CN">' + esc(l.zh) + '</p><span class="zl-en">' + esc(l.en) + '</span>'; }).join("") +
        '</div>' +
        '<div class="zl-row"><button class="zl-btn zl-btn--sm" id="st-play">Read the story aloud</button></div>' +
      '</div>' +
      '<div class="zl-card"><h3>Words in this story</h3><div class="zl-gloss">' +
        (st.glossary || []).map(function (g) { return '<span><b lang="zh-CN">' + esc(g[0]) + '</b> ' + esc(g[1]) + ' · ' + esc(g[2]) + '</span>'; }).join("") +
      '</div></div>' +
      '<div class="zl-card" id="st-quiz"><h3>Questions</h3><div id="st-items"></div></div>' +
      '<div class="zl-row"><a class="zl-btn" href="#/exam/stories">All stories</a><a class="zl-btn" href="#/exam">Menu</a></div>';

    $("#st-play", body).addEventListener("click", function () {
      speak(st.lines.map(function (l) { return l.zh; }).join(" "), 0.85);
    });

    var host = $("#st-items", body);
    st.items.forEach(function (item, n) {
      var wrap = document.createElement("div");
      wrap.style.marginBottom = "18px";
      wrap.innerHTML = '<div class="zl-q" style="font-size:18px;padding:6px 0">' + (n + 1) + '. ' + esc(item.q) + '</div><div class="zl-options"></div>';
      host.appendChild(wrap);
      var box = $(".zl-options", wrap);
      item.options.forEach(function (o, idx) {
        var b = document.createElement("button");
        b.className = "zl-opt";
        b.type = "button";
        b.innerHTML = '<b>' + "ABCD".charAt(idx) + '</b><span lang="zh-CN">' + esc(o) + '</span>';
        b.addEventListener("click", function () {
          if (box.dataset.done) return;
          box.dataset.done = "1";
          var correct = idx === item.answer;
          $$(".zl-opt", box).forEach(function (x, k) {
            x.disabled = true;
            if (k === item.answer) x.classList.add("is-right");
            if (k === idx && !correct) x.classList.add("is-wrong");
          });
          var fb = document.createElement("div");
          fb.innerHTML = feedbackHTML(correct, item.why || "");
          wrap.appendChild(fb.firstChild);
        });
        box.appendChild(b);
      });
    });
  }

  /* ---------------------------------------------------------------- nav ribbon */
  /* The host app draws its own menu: a side rail on desktop, a fixed bar on phones.
     Both get drag-to-scroll here so a long menu can be pulled left and right. */
  function draggableStrip(el) {
    if (!el || el.dataset.zlDrag) return;
    el.dataset.zlDrag = "1";
    var down = false, moved = false, startX = 0, startLeft = 0;
    el.addEventListener("pointerdown", function (e) {
      if (e.pointerType === "touch") return;      /* fingers already scroll natively */
      down = true; moved = false; startX = e.clientX; startLeft = el.scrollLeft;
      el.dataset.zlMoved = "";
    });
    window.addEventListener("pointermove", function (e) {
      if (!down) return;
      var dx = e.clientX - startX;
      if (!moved && Math.abs(dx) < 6) return;
      moved = true;
      el.classList.add("is-dragging");
      el.scrollLeft = startLeft - dx;
    });
    window.addEventListener("pointerup", function () {
      if (!down) return;
      down = false;
      el.classList.remove("is-dragging");
      if (moved) el.dataset.zlMoved = "1";
    });
    el.addEventListener("click", function (e) {
      if (el.dataset.zlMoved) {
        e.preventDefault();
        e.stopPropagation();
        el.dataset.zlMoved = "";
      }
    }, true);
  }
  function bindNavRibbon() {
    $$(".main-nav, .mobile-nav").forEach(draggableStrip);
  }
  function centerActiveNav() {
    var nav = $(".mobile-nav");
    if (!nav || nav.scrollWidth <= nav.clientWidth + 4) return;
    var a = $("a.is-active", nav);
    if (!a) return;
    var target = a.offsetLeft - (nav.clientWidth - a.offsetWidth) / 2;
    nav.scrollTo({ left: Math.max(0, target), behavior: "smooth" });
  }

  /* ---------------------------------------------------------------------- boot */
  /* The host app routes with history.pushState, which fires no hashchange event,
     so the module watches the hash itself. */
  function poll() {
    var h = location.hash || "#/";
    if (h !== lastHash) sync();
  }
  function boot() {
    mount();
    bindNavRibbon();
    window.setInterval(bindNavRibbon, 800);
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
