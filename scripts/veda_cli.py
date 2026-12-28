#!/usr/bin/env python3
"""
Four Vedas (Chaturveda) & 32-Language Crux CLI
Explore all 20,335 Vedic mantras across Rigveda, Yajurveda, Samaveda & Atharvaveda,
transliterate into 9 Indian scripts, and read the Crux in 32 languages.
"""
import argparse
import json
import os
import random
import re
import sys

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(BASE_DIR, "data")

SCRIPT_OFFSETS = {
    "devanagari": 0x0900,
    "bengali": 0x0980,
    "gurmukhi": 0x0A00,
    "gujarati": 0x0A80,
    "odia": 0x0B00,
    "tamil": 0x0B80,
    "telugu": 0x0C00,
    "kannada": 0x0C80,
    "malayalam": 0x0D00,
}

TAMIL_MAP = {
    'अ':'அ','आ':'ஆ','इ':'இ','ई':'ஈ','उ':'உ','ऊ':'ஊ','ऋ':'ரு','ए':'ஏ','ऐ':'ஐ','ओ':'ஓ','औ':'ஔ',
    'ा':'ா','ि':'ி','ी':'ீ','ु':'ு','ू':'ூ','ृ':'்ரு','े':'ே','ै':'ை','ो':'ோ','ौ':'ௌ','्':'்',
    'ं':'ம்','ँ':'ம்','ः':'꞉','ॐ':'ஓம்',
    'क':'க','ख':'க','ग':'க','घ':'க','ङ':'ங',
    'च':'ச','छ':'ச','ज':'ஜ','झ':'ஜ','ञ':'ஞ',
    'ट':'ட','ठ':'ட','ड':'ட','ढ':'ட','ण':'ண',
    'त':'த','थ':'த','द':'த','ध':'த','न':'ந',
    'प':'ப','फ':'ப','ब':'ப','भ':'ப','म':'ம',
    'य':'ய','र':'ர','ल':'ல','व':'வ','श':'ஶ','ष':'ஷ','स':'ஸ','ह':'ஹ','ळ':'ள',
    '०':'௦','१':'௧','२':'௨','३':'௩','४':'௪','५':'௫','६':'௬','७':'௭','८':'௮','९':'௯'
}

SVARA_RE = re.compile(r'[\u0951-\u0954\u1CD0-\u1CFA\uA8E0-\uA8FF]')


def transliterate_devanagari(text, target_script):
    if target_script == "devanagari" or target_script not in SCRIPT_OFFSETS:
        return text
    clean = SVARA_RE.sub("", text)
    if target_script == "tamil":
        return "".join(TAMIL_MAP.get(ch, ch) for ch in clean)
    offset = SCRIPT_OFFSETS[target_script] - 0x0900
    out = []
    for ch in clean:
        cp = ord(ch)
        if 0x0901 <= cp <= 0x0963 or 0x0966 <= cp <= 0x096F:
            out.append(chr(cp + offset))
        else:
            out.append(ch)
    return "".join(out)


def load_veda(name):
    path = os.path.join(DATA_DIR, f"{name}.json")
    with open(path, "r", encoding="utf-8") as fh:
        return json.load(fh)


def load_crux():
    with open(os.path.join(DATA_DIR, "crux_multilingual.json"), "r", encoding="utf-8") as fh:
        return json.load(fh)


def main():
    parser = argparse.ArgumentParser(description="Explore all 4 Vedas (20,335 mantras) & 32-language Crux.")
    sub = parser.add_subparsers(dest="cmd")

    p_read = sub.add_parser("read", help="Read a mantra by reference, e.g. read rigveda 3.62.10")
    p_read.add_argument("veda", choices=["rigveda", "yajurveda", "samaveda", "atharvaveda"])
    p_read.add_argument("ref", help="Mantra ref (e.g. 3.62.10, 34.1, Pur.1, 12.1.12)")
    p_read.add_argument("--script", default="devanagari", choices=list(SCRIPT_OFFSETS.keys()))

    p_search = sub.add_parser("search", help="Search across a Veda (or all)")
    p_search.add_argument("query", help="Keyword in Sanskrit, IAST, English, or Hindi")
    p_search.add_argument("--veda", default="all", choices=["all", "rigveda", "yajurveda", "samaveda", "atharvaveda"])
    p_search.add_argument("-n", "--limit", type=int, default=8)

    p_rand = sub.add_parser("random", help="Display a random Vedic mantra")
    p_rand.add_argument("--veda", default="all", choices=["all", "rigveda", "yajurveda", "samaveda", "atharvaveda"])

    p_crux = sub.add_parser("crux", help="Display the Crux of the Four Vedas")
    p_crux.add_argument("--lang", default="en", help="Language code (22 Indian + 10 World)")

    args = parser.parse_args()

    if args.cmd == "read":
        v = load_veda(args.veda)
        found = None
        for sec in v["sections"]:
            for m in sec["m"]:
                if m[0].lower() == args.ref.lower():
                    found = (sec["title"], m)
                    break
            if found:
                break
        if not found:
            sys.exit(f"Reference '{args.ref}' not found in {args.veda}.")
        sec_title, m = found
        print(f"\n=== {v['title']} ({v['sa']}) — {sec_title} · {m[0]} ===\n")
        print(transliterate_devanagari(m[1], args.script))
        print(f"\nIAST:\n{m[2]}")
        if m[3]:
            print(f"\nEN: {m[3]}")
        if m[4]:
            print(f"HI: {m[4]}")

    elif args.cmd == "search":
        names = ["rigveda", "yajurveda", "samaveda", "atharvaveda"] if args.veda == "all" else [args.veda]
        q = args.query.lower()
        hits = []
        for vn in names:
            v = load_veda(vn)
            for sec in v["sections"]:
                for m in sec["m"]:
                    if any(q in str(field).lower() for field in m):
                        hits.append((v["title"], m))
                        if len(hits) >= args.limit:
                            break
                if len(hits) >= args.limit:
                    break
            if len(hits) >= args.limit:
                break
        print(f"Showing {len(hits)} matches for '{args.query}':")
        for vt, m in hits:
            print(f"\n--- {vt} {m[0]} ---\n{m[1]}\n{m[2]}")
            if m[3]:
                print(f"EN: {m[3]}")

    elif args.cmd == "random":
        vn = random.choice(["rigveda", "yajurveda", "samaveda", "atharvaveda"]) if args.veda == "all" else args.veda
        v = load_veda(vn)
        sec = random.choice(v["sections"])
        m = random.choice(sec["m"])
        print(f"\n=== {v['title']} {m[0]} ({sec['title']}) ===\n{m[1]}\n\n{m[2]}")
        if m[3]:
            print(f"\nEN: {m[3]}")
        if m[4]:
            print(f"HI: {m[4]}")

    elif args.cmd == "crux":
        cx = load_crux()
        lang = next((l for l in cx["languages"] if l["code"] == args.lang.lower()), cx["languages"][0])
        print(f"\n=== {cx['title']} [{lang['name']} / {lang['native']}] ===")
        print(f"Essence: {lang['essence']}\n")
        for fv in cx["four_vedas"]:
            print(f"• {fv['title']} ({fv['structure']}): {fv['crux']}")
    else:
        parser.print_help()


if __name__ == "__main__":
    main()
