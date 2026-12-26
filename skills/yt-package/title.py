#!/usr/bin/env python3
"""title.py - lint a YouTube title and thumbnail pairing before you publish it.

    python3 title.py --title "..." --thumb "AI RAN IT"
    python3 title.py titles.txt            # one per line, ranked
    python3 title.py --title "..." --json

The pairing is the unit, not the title. A title that repeats the thumbnail text wastes half the
click surface, and that is the single most common mistake this checks for.

Length: YouTube truncates around 60 characters on desktop search and around 40 on a mobile home
feed. Both limits are reported because they are different failures - a desktop truncation loses the
tail, a mobile one can lose the subject.
"""
import json, re, sys, os

DESKTOP, MOBILE, HARD = 60, 40, 100
PLATFORM_LIMITS = {
    "youtube": {"fold": 40, "desktop": 60, "hard": 100, "thumb_label": "thumbnail", "thumb_max_words": 4},
    "tiktok": {"fold": 100, "desktop": 150, "hard": 2200, "thumb_label": "on-screen Frame 0", "thumb_max_words": 6},
    "reels": {"fold": 90, "desktop": 125, "hard": 2200, "thumb_label": "on-screen Frame 0", "thumb_max_words": 6},
    "shopee": {"fold": 80, "desktop": 120, "hard": 500, "thumb_label": "on-screen Frame 0", "thumb_max_words": 6},
}
VAGUE = {"amazing","incredible","insane","crazy","huge","massive","ultimate","best","powerful",
         "secret","revolutionary","mindblowing","epic","perfect","complete","everything",
         "luar","biasa","dahsyat","terbaik","sempurna","rahasia","ajaib","hebat","ampuh","lengkap"}
STOP = {"the","a","an","of","for","to","in","on","and","or","is","are","with","your","you","my","i",
        "this","that","it","how","what","why",
        "yang","dan","atau","di","ke","dari","ini","itu","untuk","pada","dengan","kenapa","apa",
        "cara","bisa","jadi","saat","tapi","kalau","jika","dalam","adalah","bikin"}

def words(t): return re.findall(r"[a-z0-9']+", t.lower())

def check(title, thumb=None, platform="youtube"):
    norm = "youtube" if platform == "yt" else platform
    plat = norm if norm in PLATFORM_LIMITS else "youtube"
    cfg = PLATFORM_LIMITS[plat]
    t = title.strip()
    n = len(t)
    issues, good = [], []
    if plat == "youtube":
        if n > cfg["hard"]: issues.append(("length", f"{n} characters - YouTube's hard limit is {cfg['hard']}"))
        elif n > cfg["desktop"]: issues.append(("length", f"{n} characters - desktop search cuts near {cfg['desktop']}"))
        else: good.append(f"{n} characters, inside the {cfg['desktop']}-character desktop cut")
        if n > cfg["fold"]:
            head = t[:cfg["fold"]].rsplit(" ", 1)[0]
            issues.append(("mobile", f'a mobile feed shows about "{head}..." - check the subject survives'))
    else:
        first_line = t.splitlines()[0]
        if n > cfg["hard"]:
            issues.append(("length", f"{n} chars - exceeds {plat} limit ({cfg['hard']})"))
        elif len(first_line) > cfg["fold"]:
            head = first_line[:cfg["fold"]].rsplit(" ", 1)[0]
            issues.append(("fold", f'{plat} caption folds near {cfg["fold"]} chars ("{head}...") - put the hook before the fold'))
        else:
            good.append(f"opening hook ({len(first_line)} chars) fits before {plat} caption fold ({cfg['fold']})")
        hashtags = re.findall(r"#\w+", t)
        if len(hashtags) > 8:
            issues.append(("hashtags", f"{len(hashtags)} hashtags - keep to 3-5 focused tags to avoid spam signals"))
        elif 1 <= len(hashtags) <= 5:
            good.append(f"{len(hashtags)} focused hashtags")

    caps = [w for w in t.split() if len(w) > 2 and w.isupper() and not w.startswith("#")]
    if len(caps) > 2: issues.append(("shouting", f"{len(caps)} all-caps words - two is the ceiling before it reads as spam"))
    elif caps: good.append(f"{len(caps)} all-caps word for emphasis")
    v = [w for w in words(t) if w in VAGUE]
    if v: issues.append(("vague", f"{', '.join(sorted(set(v)))} - swap for a number, a name or a date"))
    nums = re.findall(r"\d[\d,.]*%?", t)
    if nums: good.append(f"carries a concrete figure ({', '.join(nums[:3])})")
    else: issues.append(("no-number", "no number, date or name - the most reliable single fix"))
    if t.endswith("?") or "?" in t.splitlines()[0]: good.append("open question in the opening")
    front = [w for w in words(t)[:3] if w not in STOP]
    if not front: issues.append(("front-load", "the first three words are all filler - move the subject forward"))
    if thumb:
        tw, hw = set(words(t)) - STOP, set(words(thumb)) - STOP
        shared = tw & hw
        tlabel = cfg["thumb_label"]
        if shared:
            issues.append(("duplicate", f"{tlabel} repeats the title on {', '.join(sorted(shared))} - "
                                        f"the {tlabel} should say what the caption/title does not"))
        else:
            good.append(f"{tlabel} and title/caption carry different words")
        if len(words(thumb)) > cfg["thumb_max_words"]:
            issues.append(("thumb-length", f"{len(words(thumb))} words on {tlabel} - max {cfg['thumb_max_words']} words at feed size"))
    score = max(0, min(100, 100 - 14 * len(issues) + 4 * len(good)))
    return {"title": t, "platform": plat, "chars": n, "score": score, "issues": issues, "good": good}

def show(r):
    print(f'\n  [{r["platform"]}] "{r["title"]}"')
    print(f"  {r['chars']} chars   score {r['score']}/100")
    for k, m in r["issues"]: print(f"    x  {k:<12} {m}")
    for m in r["good"]:      print(f"    ok              {m}")

def main():
    a = sys.argv[1:]
    as_json = "--json" in a; a = [x for x in a if x != "--json"]
    thumb = a[a.index("--thumb") + 1] if "--thumb" in a else None
    platform = a[a.index("--platform") + 1].lower() if "--platform" in a else "youtube"
    if "--title" in a:
        rows = [check(a[a.index("--title") + 1], thumb, platform)]
    elif a and os.path.exists(a[0]):
        rows = [check(l, thumb, platform) for l in open(a[0]).read().splitlines() if l.strip()]
    else:
        print(__doc__); sys.exit(1)
    rows.sort(key=lambda r: -r["score"])
    if as_json: print(json.dumps(rows, indent=1)); return
    for r in rows: show(r)
    print()

if __name__ == "__main__":
    main()
