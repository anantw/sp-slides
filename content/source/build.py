"""Builds the Sopiva post library from the hand-written posts: content/sopiva-posts.json and .csv.
Run from the repo root: python3 content/source/build.py --write"""
import csv, json, re, sys, os, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib import POSTS
import posts_a, posts_b, posts_c, posts_d, posts_e, posts_f  # noqa: F401  (each appends to POSTS)
import glob, importlib
from lib import parse_txt
HERE = os.path.dirname(os.path.abspath(__file__))
SEGMENTS = [len(POSTS)]  # first batch (posts_a..f) keeps ids SV-0001..; later batches (b2_*, b3_*, ...) follow in order
files = [f for f in sorted(glob.glob(os.path.join(HERE, "batches", "*"))) if f.endswith((".txt", ".py")) and not f.endswith("__init__.py")]
prev = None
for fn in files:
    group = os.path.basename(fn).split("_")[0]
    if prev is not None and group != prev: SEGMENTS.append(len(POSTS))
    prev = group
    if fn.endswith(".txt"): parse_txt(open(fn, encoding="utf-8").read(), os.path.basename(fn))
    else: importlib.import_module("batches." + os.path.basename(fn)[:-3])
if prev is not None: SEGMENTS.append(len(POSTS))

BANNED = re.compile(r"\b(safe|unsafe|allowed|forbidden|cheat\w*|bad|guilt\w*|healthy|unhealthy|healthier|junk|poor|worst|avoid\w*|harmful|toxic|dangerous|approved|recommended|superfood\w*|detox\w*|miracle|guarantee\w*)\b", re.I)
CLAIM = re.compile(r"\b(controls?|controlling|manag(e|es|ed|ing)|treats?|treating|treatment|cur(e|es|ed|ing)|prevents?|preventing|revers(e|es|ed|ing)|heals?|dose|dosing|lowers?\s+(your\s+)?(blood|glucose|a1c|sugar)|spike[- ]free|won'?t\s+spike|no\s+spikes?)\b", re.I)
CAUTION = re.compile(r"\b(blood sugar|glucose|insulin|a1c|spikes?|dietitian|doctor|clinically|weight loss|lose weight)\b", re.I)
HYPE = re.compile(r"\b(unlock\w*|journey|game[- ]?changer|hack\w*|level up|mindset|let that sink in|read that again|here'?s the thing)\b", re.I)
NUM = re.compile(r"\d+(\.\d+)?\s?(g|grams|mg|calories|kcal|%)\b", re.I)
KINDS = "basics swaps myths newdx life holidays eatingout drinks sweets breakfast culture budget family travel caregivers crazy versus relatable claims app".split()

def stext(s): return " ".join(str(s.get(k, "") or "") for k in ["text", "sub", "title", "body", "label", "value", "from", "from_value", "to", "to_value", "note", "myth", "fact", "badge"]) + " " + " ".join(s.get("items", []))

def clean(s):
    s = {k: v for k, v in s.items() if v not in ("", None) and k != "art"}  # the tool picks graphics from the words
    if s["type"] == "list": s["items"] = s["items"][:5]
    return s

problems = []; seen = {}; topics = set()
for p in POSTS:
    p["slides"] = [clean(s) for s in p["slides"]]
    n = len(p["slides"])
    if not 8 <= n <= 9: problems.append((p["topic"], f"{n} slides before the closing slide"))
    if p["slides"][0]["type"] != "hook" or p["slides"][-1]["type"] != "try": problems.append((p["topic"], "must open with hook and end with try"))
    if p["kind"] not in KINDS: problems.append((p["topic"], "kind " + p["kind"]))
    sourced = any(s.get("source") for s in p["slides"])
    for s in p["slides"]:
        t = stext(s)
        for nm, rx in [("banned", BANNED), ("claim", CLAIM), ("caution", CAUTION), ("hype", HYPE)]:
            m = rx.search(t)
            if m: problems.append((p["topic"], f"{nm} word '{m.group(0)}': {t[:90]}"))
        if "—" in t or "!" in t: problems.append((p["topic"], "punctuation: " + t[:90]))
        if re.search(r"\b[A-Z]{5,}\b", t.replace("*", "")): problems.append((p["topic"], "caps: " + t[:90]))
        if not sourced and s["type"] not in ("label", "app") and NUM.search(t): problems.append((p["topic"], "number with no source: " + t[:90]))
    h = p["slides"][0]["text"].replace("*", "")
    if len(h.split()) > 12: problems.append((p["topic"], "long hook: " + h))
    key = re.sub(r"\W+", " ", h.lower()).strip()
    if key in seen: problems.append((p["topic"], "duplicate hook of " + seen[key]))
    seen[key] = p["topic"]
    tk = p["topic"].lower().strip()
    if tk in topics: problems.append((p["topic"], "duplicate topic"))
    topics.add(tk)
    if not p["send"] or not p["caption"] or len(p["hashtags"]) < 4: problems.append((p["topic"], "missing send, caption or tags"))
    for k in ("caption", "send"):
        m = BANNED.search(p[k]) or CLAIM.search(p[k]) or HYPE.search(p[k])
        if m or "!" in p[k] or "—" in p[k]: problems.append((p["topic"], f"{k}: {p[k]}"))
    if len(p["send"].split()) > 13: problems.append((p["topic"], "long send line"))

def hook_type(p):
    h = p["slides"][0]["text"]
    if p["kind"] == "myths": return "myth"
    if p["kind"] == "versus" or " vs " in h: return "versus"
    if h.rstrip().endswith("?"): return "question"
    if re.search(r"\d", h): return "number"
    return "statement"

# Interleave kinds so any batch of 7 or 21 has variety.
order = []; start = 0
for end in SEGMENTS:
    by = collections.defaultdict(list)
    for p in POSTS[start:end]: by[p["kind"]].append(p)
    queues = [by[k] for k in KINDS if by[k]]
    while any(queues):
        for q in queues:
            if q: order.append(q.pop(0))
    start = end
out = []
for i, p in enumerate(order):
    out.append({"id": f"SV-{i + 1:04d}", "kind": p["kind"], "topic": p["topic"], "kicker": p["kicker"], "hook_type": hook_type(p),
                "slides": p["slides"] + [{"type": "cta"}], "send": p["send"], "caption": p["caption"], "hashtags": p["hashtags"]})

print("posts:", len(out))
print("by kind:", dict(collections.Counter(p["kind"] for p in out)))
print("slides per post (with closing slide):", dict(sorted(collections.Counter(len(p["slides"]) for p in out).items())))
print("slide types:", dict(collections.Counter(s["type"] for p in out for s in p["slides"])))
print("problems:", len(problems))
for t, m in problems: print("  -", t, "|", m)

if "--write" in sys.argv and not problems:
    root = os.getcwd()
    json.dump(out, open(os.path.join(root, "content/sopiva-posts.json"), "w"), ensure_ascii=False, indent=1)
    with open(os.path.join(root, "content/sopiva-posts.csv"), "w", newline="") as fh:
        w = csv.writer(fh); w.writerow(["post", "type", "graphic", "a", "b", "c", "d", "e", "f"])
        for p in out:
            pid = p["id"]
            for k in ["id", "kind", "kicker"]: w.writerow([pid, k, "", p[k]])
            for s in p["slides"]:
                t = s["type"]
                if t == "cta": continue
                art = s.get("art", "")
                parts = {"hook": [s.get("text"), s.get("sub"), s.get("badge")], "point": [s.get("title"), s.get("body")],
                         "stat": [s.get("value"), s.get("label"), s.get("sub"), s.get("source")],
                         "swap": [s.get("from"), s.get("from_value"), s.get("to"), s.get("to_value"), s.get("note"), s.get("source")],
                         "label": [s.get("row"), s.get("title"), s.get("body")], "myth": [s.get("myth"), s.get("fact")],
                         "list": [s.get("title")] + s.get("items", []), "try": [s.get("text"), s.get("sub")], "line": [s.get("text"), s.get("sub")],
                         "app": [s.get("title"), s.get("body"), s.get("verdict"), s.get("product"), s.get("portion")]}[t]
                w.writerow([pid, t, art] + [x or "" for x in parts])
            w.writerow([pid, "send", "", p["send"]]); w.writerow([pid, "caption", "", p["caption"]]); w.writerow([pid, "hashtags", "", ", ".join(p["hashtags"])])
    print("written")
elif "--write" in sys.argv:
    print("not written: fix the problems first")
