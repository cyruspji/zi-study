#!/usr/bin/env python3
"""Build assets/zi-speak-data.js for the Speaking book (探索汉语 · 入门篇).

Run:  python3 tools/make_speak_data.py [--check]

Inputs
  tools/content/speak_vocab.py      lessons, words, word parts, proper nouns
  tools/content/speak_examples.py   one example sentence per head word

The pinyin of every example sentence is generated here with pypinyin and kept in
tools/content/speak_pinyin_cache.json so later runs stay stable.
"""
import datetime
import importlib.util
import json
import os
import re
import sys
import unicodedata

from pypinyin import Style, pinyin

HERE = os.path.dirname(os.path.abspath(__file__))
CONTENT = os.path.join(HERE, "content")
OUT = os.path.join(HERE, "..", "assets", "zi-speak-data.js")
CACHE = os.path.join(CONTENT, "speak_pinyin_cache.json")

HANZI_RE = re.compile(r"[\u3400-\u9fff]")
PUNCT = "。？！，、；：…“”‘’（）《》〈〉—－·,.?!:;()\"' \t\n"


def load(name):
    path = os.path.join(CONTENT, name + ".py")
    spec = importlib.util.spec_from_file_location("speak_" + name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def hanzi_only(s):
    return "".join(ch for ch in s if HANZI_RE.match(ch))


def toneless(s):
    s = s.replace("ü", "v").replace("ǖ", "v").replace("ǘ", "v").replace("ǚ", "v").replace("ǜ", "v")
    s = unicodedata.normalize("NFD", s)
    return "".join(ch for ch in s if unicodedata.category(ch) != "Mn")


TONE_MARK = {}
for _tone, _chars in enumerate(["āēīōūǖ", "áéíóúǘ", "ǎěǐǒǔǚ", "àèìòùǜ"], start=1):
    for _c in _chars:
        TONE_MARK[_c] = _tone


def tone_of(syl):
    for ch in reversed(syl):
        if ch in TONE_MARK:
            return TONE_MARK[ch]
    return 0


# 儿 is written on the syllable before it only in these words of this book
ER_MERGE_AFTER = "这那哪下点天串馆"

# the dictionary reading of a character that is wrong in these sentences
SENTENCE_FIX = {
    "王老师教我们汉语。": "wáng lǎo shī jiāo wǒ men hàn yǔ",
    "请数一下钱。": "qǐng shǔ yí xià qián",
    "我量一下儿体温。": "wǒ liáng yí xiàr tǐ wēn",
    "这条路很长。": "zhè tiáo lù hěn cháng",
    "对不起，我迟到了。": "duìbuqǐ wǒ chí dào le",
    "对不起，我迟到十分钟。": "duìbuqǐ wǒ chí dào shí fēn zhōng",
}
CHAR_FIX = {"片": "piàn"}


def sentence_pinyin(text, cache):
    """Pinyin for a sentence: syllables only, with 一/不 tone sandhi applied."""
    if text in cache:
        return cache[text]
    if text in SENTENCE_FIX:
        cache[text] = SENTENCE_FIX[text]
        return cache[text]

    raw = pinyin(text, style=Style.TONE, errors=lambda x: [[c] for c in x])
    pairs = []
    for ch, item in zip(text, raw):
        if not HANZI_RE.match(ch):
            continue
        syl = item[0]
        if ch in CHAR_FIX:
            syl = CHAR_FIX[ch]
        pairs.append([ch, syl])

    # 儿化: fold ér into the syllable before it
    folded = []
    for i, (ch, syl) in enumerate(pairs):
        if ch == "儿" and syl == "ér" and folded and folded[-1][0] in ER_MERGE_AFTER:
            folded[-1][1] = folded[-1][1] + "r"
        else:
            folded.append([ch, syl])

    # 一 and 不 sandhi
    for i, pair in enumerate(folded):
        ch, syl = pair
        nxt = folded[i + 1][1] if i + 1 < len(folded) else ""
        prev = folded[i - 1][1] if i > 0 else ""
        if ch == "一" and syl == "yī":
            if prev in ("dì", "shí", "bǎi", "qiān", "wàn"):
                continue
            if nxt:
                pair[1] = "yí" if tone_of(nxt) == 4 else "yì"
        elif ch == "不" and syl == "bù":
            if nxt and tone_of(nxt) == 4:
                pair[1] = "bú"

    value = " ".join(p[1] for p in folded)
    cache[text] = value
    return value


def main():
    check = "--check" in sys.argv
    vocab = load("speak_vocab")
    examples = load("speak_examples")

    cache = {}
    if os.path.exists(CACHE):
        cache = json.load(open(CACHE, encoding="utf-8"))

    errors, warnings = [], []

    # ---- examples index
    ex_map = {}
    for row in examples.EXAMPLES:
        if len(row) != 4:
            errors.append("example row needs 4 fields: %r" % (row,))
            continue
        n, word, zh, en = row
        key = (n, word)
        if key in ex_map:
            errors.append("duplicate example: lesson %s %s" % key)
        ex_map[key] = (zh, en)

    used = set()
    lessons_out = []
    total_words = 0
    total_subs = 0
    total_proper = 0

    for lesson in vocab.LESSONS:
        n = lesson["n"]
        words_out = []
        for item in lesson["words"]:
            h, p, e = item[0], item[1], item[2]
            subs_raw = item[3] if len(item) > 3 else []
            key = (n, h)
            used.add(key)
            if key not in ex_map:
                errors.append("missing example: lesson %d %s" % (n, h))
                zh = en = ""
            else:
                zh, en = ex_map[key]
                # the head word must really occur in its sentence
                parts = [x for x in re.split(r"……|[()（）]", h) if x]
                for part in parts:
                    if part and part not in zh:
                        warnings.append("word not in sentence: lesson %d %s / %s" % (n, h, zh))
                if not zh.endswith(("。", "？", "！")):
                    errors.append("sentence needs final punctuation: %s" % zh)
            subs = []
            for s in subs_raw:
                subs.append({"h": s[0], "p": s[1], "e": s[2]})
                total_subs += 1
            entry = {
                "h": h,
                "p": p,
                "e": e,
                "ex": zh,
                "exP": sentence_pinyin(zh, cache) if zh else "",
                "exE": en,
            }
            if subs:
                entry["subs"] = subs
            words_out.append(entry)
            total_words += 1

        proper_out = []
        for item in lesson.get("proper", []):
            proper_out.append({"h": item[0], "p": item[1], "e": item[2]})
            total_proper += 1

        title = lesson.get("title")
        lessons_out.append({
            "n": n,
            "title": title,
            "titlePinyin": sentence_pinyin(title, cache) if title else "",
            "topic": lesson.get("topic"),
            "words": words_out,
            "proper": proper_out,
        })

    for key in ex_map:
        if key not in used:
            warnings.append("example for an unknown word: lesson %d %s" % key)

    data = {
        "generated": datetime.date.today().isoformat(),
        "book": vocab.BOOK,
        "stats": {
            "lessons": len(lessons_out),
            "words": total_words,
            "parts": total_subs,
            "proper": total_proper,
            "examples": total_words,
        },
        "lessons": lessons_out,
    }

    for w in warnings:
        print("warn: " + w)
    for e in errors:
        print("error: " + e)

    if check:
        print("checked %d lessons, %d words, %d parts, %d proper nouns, %d examples" %
              (len(lessons_out), total_words, total_subs, total_proper, total_words))
        return 1 if errors else 0

    if errors:
        print("build stopped: fix the errors above")
        return 1

    with open(CACHE, "w", encoding="utf-8") as f:
        json.dump(cache, f, ensure_ascii=False, indent=0, sort_keys=True)

    payload = json.dumps(data, ensure_ascii=False, separators=(",", ":"))
    with open(OUT, "w", encoding="utf-8") as f:
        f.write("/* Zi Speaking data - generated by tools/make_speak_data.py */\n")
        f.write("window.ZI_SPEAK_DATA=%s;\n" % payload)

    print("wrote %s  (%d lessons, %d words, %d parts, %d proper, %.1f KB)" %
          (os.path.relpath(OUT, HERE), len(lessons_out), total_words, total_subs,
           total_proper, len(payload) / 1024.0))
    return 0


if __name__ == "__main__":
    sys.exit(main())
