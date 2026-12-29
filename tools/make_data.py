#!/usr/bin/env python3
"""Build assets/zi-lab-data.js from the content modules in tools/content/.

Run:  python3 tools/make_data.py [--check]
"""
import importlib.util
import json
import os
import re
import sys
import unicodedata

HERE = os.path.dirname(os.path.abspath(__file__))
CONTENT = os.path.join(HERE, "content")
OUT = os.path.join(HERE, "..", "assets", "zi-lab-data.js")

BANDS = [
    {"scope": "Lessons 1–4", "lessons": [1, 4], "exams": 3, "minutes": 30},
    {"scope": "Lessons 5–7", "lessons": [5, 7], "exams": 2, "minutes": 30},
    {"scope": "Lessons 8–11", "lessons": [8, 11], "exams": 3, "minutes": 30},
    {"scope": "Lessons 12–15", "lessons": [12, 15], "exams": 2, "minutes": 35},
    {"scope": "Lessons 16–19", "lessons": [16, 19], "exams": 3, "minutes": 35},
    {"scope": "Lessons 20–23", "lessons": [20, 23], "exams": 2, "minutes": 35},
    {"scope": "Lessons 24–26", "lessons": [24, 26], "exams": 3, "minutes": 40},
    {"scope": "Lessons 27–28", "lessons": [27, 28], "exams": 2, "minutes": 40},
]

HANZI_RE = re.compile(r"[\u4e00-\u9fff]")
PUNCT = "。？！，、；：…\u3000 \t\n"


def load(name):
    path = os.path.join(CONTENT, name + ".py")
    spec = importlib.util.spec_from_file_location("content_" + name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def strip_punct(s):
    return "".join(ch for ch in s if ch not in PUNCT)


def tone_off(s):
    s = s.replace("ü", "v").replace("ǖ", "v").replace("ǘ", "v").replace("ǚ", "v").replace("ǜ", "v")
    s = unicodedata.normalize("NFD", s)
    return "".join(ch for ch in s if unicodedata.category(ch) != "Mn")


# --------------------------------------------------------------------------- build
def main():
    vocab = json.load(open(os.path.join(CONTENT, "vocab.json"), encoding="utf-8"))
    old_exams = json.load(open(os.path.join(CONTENT, "old_exams.json"), encoding="utf-8"))
    errors = []
    warnings = []

    def band_of(b):
        return BANDS[b]

    # ---- fix pool
    fixmod = load("fix")
    fix_items = []
    fix_by_band = {}
    for t in fixmod.FIX_WORD:
        b, toks, wrong, fixes, answer, why = t
        tokens = toks.split("|")
        fixes_l = fixes.split("|")
        if not (0 <= wrong < len(tokens)):
            errors.append("fix wrong index: %s" % toks)
        if len(fixes_l) != 3:
            errors.append("fix needs 3 fixes: %s" % toks)
        if not (0 <= answer < len(fixes_l)):
            errors.append("fix answer index: %s" % toks)
        if fixes_l[answer] == tokens[wrong]:
            errors.append("fix answer equals wrong token: %s" % toks)
        it = {
            "mode": "word",
            "tokens": tokens,
            "wrong": wrong,
            "fixes": fixes_l,
            "answer": answer,
            "why": why,
            "scope": band_of(b)["scope"],
            "lessons": band_of(b)["lessons"],
            "_band": b,
        }
        fix_items.append(it)
        fix_by_band.setdefault(b, []).append(it)
    for t in fixmod.FIX_SWAP:
        b, toks, a, c, why = t
        tokens = toks.split("|")
        if not (0 <= a < len(tokens) and 0 <= c < len(tokens)) or a == c:
            errors.append("fix swap pair: %s" % toks)
        it = {
            "mode": "swap",
            "tokens": tokens,
            "pair": [a, c],
            "why": why,
            "scope": band_of(b)["scope"],
            "lessons": band_of(b)["lessons"],
            "_band": b,
        }
        fix_items.append(it)
        fix_by_band.setdefault(b, []).append(it)

    # interleave words and swaps so every paper meets both kinds of error
    for b, lst in fix_by_band.items():
        words = [x for x in lst if x["mode"] == "word"]
        swaps = [x for x in lst if x["mode"] == "swap"]
        mixed = []
        while words or swaps:
            if words:
                mixed.append(words.pop(0))
            if swaps:
                mixed.append(swaps.pop(0))
        fix_by_band[b] = mixed

    # ---- build pool
    bmod = load("build")
    build_general, build_pattern = {}, {}
    for t in bmod.BUILD:
        b, kind, words, answer, pinyin, en, focus, why = t
        wl = words.split("|")
        if strip_punct(answer) != "".join(wl):
            errors.append("build words != answer: %s / %s" % ("".join(wl), answer))
        if not answer.endswith(("。", "？", "！")):
            errors.append("build answer needs final punctuation: %s" % answer)
        nz = len(HANZI_RE.findall(answer))
        npy = len([x for x in pinyin.replace("’", " ").replace("'", " ").split() if x])
        npy += answer.count("儿")      # 儿化 syllables are written together with the one before
        if nz != npy:
            warnings.append("build pinyin syllables %d != hanzi %d: %s (%s)" % (npy, nz, answer, pinyin))
        if len(set(wl)) != len(wl):
            errors.append("build has duplicate chunks: %s" % answer)
        it = {
            "words": wl,
            "answer": answer,
            "pinyin": pinyin,
            "en": en,
            "focus": focus,
            "why": why,
            "scope": band_of(b)["scope"],
            "lessons": band_of(b)["lessons"],
            "_band": b,
        }
        (build_general if kind == "g" else build_pattern).setdefault(b, []).append(it)

    # ---- mc banks
    def mc_bank(name, listname, default_q, kind="mc"):
        mod = load(name)
        out = {}
        for t in getattr(mod, listname):
            b, zh, opts, answer, why = t[0], t[1], t[2], t[3], t[4]
            q = t[5] if len(t) > 5 else default_q
            options = opts.split("|")
            if "___" not in zh:
                errors.append("%s item without blank: %s" % (name, zh))
            if len(options) != 4 or len(set(options)) != 4:
                errors.append("%s needs 4 distinct options: %s" % (name, zh))
            if not (0 <= answer < len(options)):
                errors.append("%s answer index: %s" % (name, zh))
            out.setdefault(b, []).append({
                "q": q, "zh": zh, "options": options, "answer": answer, "why": why,
                "scope": band_of(b)["scope"], "lessons": band_of(b)["lessons"], "_band": b,
            })
        return out

    grammar = mc_bank("grammar", "GRAMMAR", "Choose the word that fits the blank.")
    measure = mc_bank("measure", "MEASURE", "Choose the right measure word.")

    # ---- radical bank
    rmod = load("radical")
    radical = {}
    for t in rmod.RADICAL:
        b, mode, a, opts, answer, why = t
        options = opts.split("|")
        if len(options) != 4 or len(set(options)) != 4:
            errors.append("radical needs 4 options: %s" % opts)
        if not (0 <= answer < 4):
            errors.append("radical answer index: %s" % opts)
        if mode == "build":
            parts = a.split("+")
            if "".join(parts) in options and options[answer] != "".join(parts):
                errors.append("radical build answer mismatch: %s" % a)
            item = {"q": "Which character is built from these parts?", "parts": parts,
                    "options": options, "answer": answer, "why": why}
        else:
            item = {"q": "Which parts build this character?", "mode": "split", "char": a,
                    "options": options, "answer": answer, "why": why}
        item.update({"scope": band_of(b)["scope"], "lessons": band_of(b)["lessons"], "_band": b})
        radical.setdefault(b, []).append(item)

    # ---- radical handwriting pool: parts -> character, with a reading
    gloss = getattr(rmod, "RADICAL_GLOSS", {})
    radical_pool = []
    for b in sorted(radical):
        for it in radical[b]:
            if it.get("mode") == "split":
                parts = it["options"][it["answer"]].split("+")
                char = it["char"]
            else:
                parts = it["parts"]
                char = it["options"][it["answer"]]
            py, _, en = gloss.get(char, "|").partition("|")
            radical_pool.append({"parts": parts, "char": char, "pinyin": py, "en": en,
                                 "why": it.get("why", ""), "scope": it["scope"],
                                 "lessons": it["lessons"]})

    # ---- radical groups: one radical -> every character in the book that contains it.
    # The radical exam only shows the radical, so the learner can write any character of
    # the group and then check that the radical really is one of its parts.
    radical_groups = []
    group_index = {}
    for entry in radical_pool:
        rad = entry["parts"][0]
        group = group_index.get(rad)
        if group is None:
            group = {"radical": rad, "chars": []}
            group_index[rad] = group
            radical_groups.append(group)
        if any(c["char"] == entry["char"] for c in group["chars"]):
            continue
        group["chars"].append({
            "char": entry["char"],
            "parts": entry["parts"],
            "pinyin": entry["pinyin"],
            "en": entry["en"],
            "scope": entry["scope"],
            "lessons": entry["lessons"],
        })

    def radical_item(group):
        chars = group["chars"]
        sample = ", ".join("%s (%s)" % (c["char"], " + ".join(c["parts"])) for c in chars[:4])
        if len(chars) > 4:
            sample += ", …"
        return {
            "q": "Write a whole character that contains this radical.",
            "radical": group["radical"],
            "accept": [c["char"] for c in chars],
            "chars": [{"char": c["char"], "parts": c["parts"], "pinyin": c["pinyin"], "en": c["en"]}
                      for c in chars],
            "why": "%s is one of the parts of %s." % (group["radical"], sample),
            "scope": chars[0]["scope"],
        }

    def radical_groups_for_full_exam(n):
        """One radical per lesson band, then the richest groups, never repeating a radical."""
        picked, seen = [], set()
        for band in BANDS:
            for group in radical_groups:
                if group["radical"] in seen:
                    continue
                if any(c["scope"] == band["scope"] for c in group["chars"]):
                    picked.append(group)
                    seen.add(group["radical"])
                    break
        for group in sorted(radical_groups, key=lambda g: (-len(g["chars"]), g["radical"])):
            if len(picked) >= n:
                break
            if group["radical"] in seen:
                continue
            picked.append(group)
            seen.add(group["radical"])
        return picked[:n]

    # ---- pinyin bank
    pmod = load("pinyin")
    pinyin = {}
    for t in pmod.PINYIN:
        b, zh, py, en, extra = t[0], t[1], t[2], t[3], (t[4] if len(t) > 4 else "")
        if len(HANZI_RE.findall(zh)) != len([x for x in py.split() if x]):
            warnings.append("pinyin syllables mismatch: %s / %s" % (zh, py))
        item = {"q": "Write the pinyin (tones included).", "zh": zh, "answer": py, "en": en,
                "accept": [x for x in extra.split("|") if x],
                "why": "Read it aloud: %s — %s" % (py, en)}
        item.update({"scope": band_of(b)["scope"], "lessons": band_of(b)["lessons"], "_band": b})
        pinyin.setdefault(b, []).append(item)

    # ---- hanzi bank
    hmod = load("hanzi")
    hanzi = {}
    for t in hmod.HANZI:
        b, py, en, zh, extra = t[0], t[1], t[2], t[3], (t[4] if len(t) > 4 else "")
        item = {"q": "Write the character.", "pinyin": py, "en": en, "answer": zh,
                "accept": [x for x in extra.split("|") if x],
                "why": "%s — %s" % (zh, en)}
        item.update({"scope": band_of(b)["scope"], "lessons": band_of(b)["lessons"], "_band": b})
        hanzi.setdefault(b, []).append(item)

    # ---- stories
    smod = load("stories")
    stories = []
    word_set = {}
    for w in vocab:
        word_set.setdefault(w[0], (w[1], w[2]))

    def auto_glossary(lines, limit=18):
        text = "".join(l["zh"] for l in lines)
        keys = sorted(word_set.keys(), key=len, reverse=True)
        found, i = [], 0
        while i < len(text):
            hit = None
            for k in keys:
                if len(k) > 1 and text.startswith(k, i):
                    hit = k
                    break
            if hit:
                if hit not in [f[0] for f in found]:
                    found.append([hit, word_set[hit][0], word_set[hit][1]])
                i += len(hit)
            else:
                i += 1
        return found[:limit]

    for idx, st in enumerate(smod.STORIES):
        sid = "s%d" % (idx + 1)
        items = []
        for q in st["items"]:
            qtext, opts, ans, why = q[0], q[1].split("|"), q[2], q[3]
            if len(opts) != 4:
                errors.append("story %s question needs 4 options: %s" % (sid, qtext))
            items.append({"q": qtext, "options": opts, "answer": ans, "why": why})
        lines = [{"zh": l[0], "en": l[1]} for l in st["lines"]]
        story = {
            "id": sid,
            "title": st["title"],
            "english": st["english"],
            "scope": band_of(st["band"])["scope"],
            "lessons": band_of(st["band"])["lessons"],
            "lines": lines,
            "items": items,
            "glossary": st.get("glossary") or auto_glossary(lines),
            "_band": st["band"],
        }
        if len(items) < 4:
            errors.append("story %s has %d questions" % (sid, len(items)))
        pos = [q["answer"] for q in items]
        if len(items) >= 3 and len(set(pos)) < 2:
            errors.append("story %s answers all in the same position: %s" % (sid, pos))
        stories.append(story)

    # ---- listening bank (tools/content/listen.py, else the old papers' items)
    listen = {}
    lpath = os.path.join(CONTENT, "listen.py")
    if os.path.exists(lpath):
        for it in load("listen").ITEMS:
            listen.setdefault(it["_band"], []).append(it)
    else:
        for i, ex in enumerate(old_exams):
            for sec in ex["sections"]:
                if sec["kind"] == "listen":
                    for it in sec["items"]:
                        it["_band"] = i
                        listen.setdefault(i, []).append(it)

    # ------------------------------------------------------------------ assemble exams
    exams = []
    n = 0
    for b, meta in enumerate(BANDS):
        for k in range(meta["exams"]):
            n += 1
            eid = "e%d" % n
            title = "Mock Exam %d" % n
            sections = []

            def take(bank, per, start):
                src = bank.get(b, [])
                if not src:
                    errors.append("band %d has no items for exam %d" % (b, n))
                    return []
                out = []
                for j in range(per):
                    out.append(src[(start + j) % len(src)])
                return out

            # 1 radicals
            r = take(radical, 3, k * 3)
            sections.append({"kind": "radical", "title": "Part 1 · Build characters from parts",
                             "hint": "Look at the parts, then choose the character they build (or the parts that build the character).",
                             "items": r})
            # 2 pinyin
            sections.append({"kind": "pinyin", "title": "Part 2 · Write the pinyin",
                             "hint": "Type the pinyin of each word, with tone marks. Tone numbers (ni3) are accepted.",
                             "items": take(pinyin, 3, k * 3)})
            # 3 hanzi from pinyin
            sections.append({"kind": "hanzi", "title": "Part 3 · Write the character",
                             "hint": "You see the pinyin and the meaning. Write the character — type it or write it on the pad.",
                             "items": take(hanzi, 3, k * 3)})
            # 4 measure words
            sections.append({"kind": "mc", "title": "Part 4 · Measure words",
                             "hint": "Choose the measure word that fits the noun.",
                             "items": take(measure, 3, k * 3)})
            # 5 grammar
            sections.append({"kind": "mc", "title": "Part 5 · Grammar",
                             "hint": "Choose the word that completes the sentence.",
                             "items": take(grammar, 3, k * 3)})
            # 6 build
            sections.append({"kind": "build", "title": "Part 6 · Build the sentence",
                             "hint": "Tap the chunks in the right order.",
                             "items": take(build_general, 3, k * 3)})
            # 7 fix
            sections.append({"kind": "fix", "title": "Part 7 · Find the mistake",
                             "hint": "One word is wrong, or two words have swapped places.",
                             "items": take(fix_by_band, 3, k * 3)})
            # 8 pattern build
            sections.append({"kind": "build", "title": "Part 8 · Build with a grammar pattern",
                             "hint": "Each sentence practises one grammar pattern. Read the pattern label first.",
                             "items": take(build_pattern, 2, k * 2)})
            # 9 reading
            st = stories[(n - 1) % len(stories)]
            rq = st["items"][:3]
            sections.append({"kind": "read", "title": "Part 9 · Reading",
                             "hint": "Read the story, then answer.",
                             "passage": {"title": st["title"], "lines": st["lines"]},
                             "items": rq})
            # 10 listening
            sections.append({"kind": "listen", "title": "Part 10 · Listening",
                             "hint": "Listen, then choose.",
                             "items": take(listen, 2, k * 2)})

            exams.append({
                "id": eid, "title": title, "scope": meta["scope"], "lessons": meta["lessons"],
                "minutes": meta["minutes"], "sections": sections,
            })

    # ------------------------------------------------------------------ strip internals
    def clean(items):
        out = []
        for it in items:
            o = {k: v for k, v in it.items() if not k.startswith("_")}
            out.append(o)
        return out

    for ex in exams:
        for sec in ex["sections"]:
            sec["items"] = clean(sec["items"])

    # ---------------------------------------------------------------- extra exams
    # Two whole-book papers: one with every kind of question, one that is only
    # reading — each of them walks through all eight lesson bands.
    def round_robin(bank, n):
        """n items drawn across all eight lesson bands, evenly spread over the book."""
        if n >= len(BANDS):
            order = [i % len(BANDS) for i in range(n)]
        else:                              # fewer items than bands: spread them out
            last = len(BANDS) - 1
            order = [(i * last) // max(1, n - 1) for i in range(n)]
        out = []
        for i, b in enumerate(order):
            src = bank.get(b, [])
            if not src:
                errors.append("round robin: band %d has no items" % b)
                continue
            out.append(src[(i // len(BANDS)) % len(src)])
        return out

    stories_by_band = {}
    for st in stories:
        stories_by_band.setdefault(st["_band"], []).append(st)

    full_sections = [
        {"kind": "radical", "title": "Part 1 · Write from the radical",
         "hint": "Only the radical is given — no other part, no pinyin, no options. Write a whole character that contains it from memory, on the pad, then check that the radical really is one of its parts.",
         "items": [radical_item(g) for g in radical_groups_for_full_exam(10)]},
        {"kind": "pinyin", "title": "Part 2 · Write the pinyin",
         "hint": "Type the pinyin with tone marks. Tone numbers (ni3) are accepted.",
         "items": round_robin(pinyin, 10)},
        {"kind": "hanzi", "title": "Part 3 · Write the character",
         "hint": "You see the pinyin and the meaning. Type the character or write it on the pad.",
         "items": round_robin(hanzi, 10)},
        {"kind": "mc", "title": "Part 4 · Measure words",
         "hint": "Choose the measure word that fits the noun.",
         "items": round_robin(measure, 10)},
        {"kind": "mc", "title": "Part 5 · Grammar",
         "hint": "Choose the word that completes the sentence.",
         "items": round_robin(grammar, 10)},
        {"kind": "build", "title": "Part 6 · Build the sentence",
         "hint": "Tap the chunks in the right order.",
         "items": round_robin(build_general, 14)},
        {"kind": "fix", "title": "Part 7 · Find the mistake",
         "hint": "One word is wrong, or two words have swapped places.",
         "items": round_robin(fix_by_band, 14)},
        {"kind": "build", "title": "Part 8 · Build with a grammar pattern",
         "hint": "Each sentence practises one grammar pattern. Read the pattern label first.",
         "items": round_robin(build_pattern, 8)},
    ]
    for title, band in (("Part 9 · Reading · lower lessons", 2), ("Part 10 · Reading · higher lessons", 7)):
        st = stories_by_band[band][0]
        full_sections.append({
            "kind": "read", "title": title, "hint": "Read the story, then answer.",
            "passage": {"title": st["title"], "lines": st["lines"]},
            "items": st["items"][:4],
        })
    full_sections.append({
        "kind": "listen", "title": "Part 11 · Listening", "hint": "Listen, then choose.",
        "items": round_robin(listen, 6),
    })

    full_exam = {
        "id": "full", "title": "Full-book exam",
        "scope": "Lessons 1–28 · every band", "lessons": [1, 28], "minutes": 60,
        "sections": full_sections,
    }

    reading_sections = []
    for b in range(len(BANDS)):
        st = stories_by_band[b][0]
        reading_sections.append({
            "kind": "read", "title": "Story · " + BANDS[b]["scope"],
            "hint": "Read the story, then answer.",
            "passage": {"title": st["title"], "lines": st["lines"]},
            "items": st["items"][:4],
        })
    reading_exam = {
        "id": "reading", "title": "Reading exam · whole book",
        "scope": "Lessons 1–28 · eight stories", "lessons": [1, 28], "minutes": 45,
        "sections": reading_sections,
    }

    extra_exams = [full_exam, reading_exam]
    for ex in extra_exams:
        for sec in ex["sections"]:
            sec["items"] = clean(sec["items"])

    # ------------------------------------------------------------------ grammar lab
    grammar_lab = []
    if os.path.exists(os.path.join(CONTENT, "grammar_lab.py")):
        grammar_lab = load("grammar_lab").build()
        ids = set()
        for gp in grammar_lab:
            if gp["id"] in ids:
                errors.append("duplicate grammar point id: %s" % gp["id"])
            ids.add(gp["id"])
            if len(gp["items"]) < 100:
                errors.append("grammar point %s has only %d drills" % (gp["id"], len(gp["items"])))
            for kind in ("mc", "fill", "fix", "build", "tf", "pick"):
                if not gp["counts"].get(kind):
                    errors.append("grammar point %s has no %s drills" % (gp["id"], kind))

    # -------------------------------------------------------------- measure lab
    measure_lab = []
    if os.path.exists(os.path.join(CONTENT, "measure_lab.py")):
        measure_lab = load("measure_lab").build()
        ids = set()
        for mp in measure_lab:
            if mp["id"] in ids:
                errors.append("duplicate measure topic id: %s" % mp["id"])
            ids.add(mp["id"])
            if mp["group"] not in ("measure", "collocation"):
                errors.append("measure topic %s has a bad group" % mp["id"])
            if len(mp["items"]) < 100:
                errors.append("measure topic %s has only %d drills" % (mp["id"], len(mp["items"])))
            for kind in ("mc", "fill", "fix", "build", "tf", "pick"):
                if not mp["counts"].get(kind):
                    errors.append("measure topic %s has no %s drills" % (mp["id"], kind))

    data = {
        "generated": "2026-12-25",
        "vocab": vocab,
        "exams": exams,
        "extraExams": extra_exams,
        "radicalPool": radical_pool,
        "radicalGroups": radical_groups,
        "fixPool": clean(fix_items),
        "buildPool": clean([x for lst in build_general.values() for x in lst] +
                           [x for lst in build_pattern.values() for x in lst]),
        "stories": clean(stories),
        "grammarLab": grammar_lab,
        "measureLab": measure_lab,
    }

    # ------------------------------------------------------------------ global checks
    seen = {}
    for it in data["fixPool"]:
        key = "".join(it["tokens"])
        if key in seen:
            errors.append("duplicate fix sentence: %s" % key)
        seen[key] = 1
    seen = {}
    for it in data["buildPool"]:
        if it["answer"] in seen:
            errors.append("duplicate build sentence: %s" % it["answer"])
        seen[it["answer"]] = 1
    seen = {}
    for st in data["stories"]:
        if st["title"] in seen:
            errors.append("duplicate story title: %s" % st["title"])
        seen[st["title"]] = 1

    counts = {
        "exams": len(data["exams"]),
        "questions_per_exam": sorted(set(sum(len(s["items"]) for s in e["sections"]) for e in data["exams"])),
        "fixPool": len(data["fixPool"]),
        "buildPool": len(data["buildPool"]),
        "stories": len(data["stories"]),
        "story_questions": [len(s["items"]) for s in data["stories"]],
        "story_lines": [len(s["lines"]) for s in data["stories"]],
        "extra_exams": [(e["id"], sum(len(x["items"]) for x in e["sections"])) for e in data["extraExams"]],
        "radicalPool": len(data["radicalPool"]),
        "radicalGroups": [(g["radical"], len(g["chars"])) for g in data["radicalGroups"]],
        "grammar_points": len(data["grammarLab"]),
        "grammar_drills": [len(g["items"]) for g in data["grammarLab"]],
        "measure_topics": [(m["id"], len(m["items"])) for m in data["measureLab"]],
    }
    print(json.dumps(counts, ensure_ascii=False))

    if errors:
        print("\nERRORS (%d):" % len(errors))
        for e in errors[:60]:
            print(" -", e)
    if warnings:
        print("\nWARNINGS (%d):" % len(warnings))
        for w in warnings[:60]:
            print(" -", w)
    if "--check" in sys.argv:
        return 1 if errors else 0

    blob = json.dumps(data, ensure_ascii=False, separators=(",", ":"))
    js = "/* Zi Exam Lab data - generated by tools/make_data.py */\nwindow.ZI_LAB_DATA=" + blob + ";\n"
    with open(OUT, "w", encoding="utf-8") as f:
        f.write(js)
    print("wrote %s (%.0f KB)" % (OUT, len(js) / 1024))
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
