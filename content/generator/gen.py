"""Builds the Sopiva bulk post library: sopiva-posts.json and sopiva-posts.csv."""
import csv, json, random, re, sys, collections
import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sits import KINDS
import sits2, sits3  # noqa: F401  (they register more kinds)
from more import *

BASE_TAGS = ["diabetes", "type2diabetes", "prediabetes"]
BADGES = ["Save this", "Try this", "Read this first", "Quick tips"]
CAPTION_OPENERS = ["Small changes add up when you can see the numbers.", "No special foods, just a plan.", "Save this for the next time it comes up.",
  "Knowing the portion makes it easier.", "A plan you make ahead beats a decision made hungry.", "Share it with someone who would find it useful.",
  "One step at a time is still progress.", "The label usually settles it.", "Fit, not perfect.", "Food you love can still fit."]
GLOBAL_TEMPLATES = [("list", "*{S}*, made simpler: {n} tips"), ("howto", "Save this for *{s}*"), ("question", "Struggling with *{s}*? Start here."), ("callout", "Let's talk about *{s}*.")]
CTA = {"type": "cta"}
posts = []

def cap(s): return s[:1].upper() + s[1:]
def hook(text, sub="", badge="", art=""):
    i = next((k for k, ch in enumerate(text) if ch != "*"), 0)
    if text[i].isalpha(): text = text[:i] + text[i].upper() + text[i + 1:]
    return {"type": "hook", "text": text, "sub": sub, "badge": badge, "art": art}
def point(t, b, art=""): d = {"type": "point", "title": t, "body": b}; d.update({"art": art} if art else {}); return d
def line(t, s=""): return {"type": "line", "text": t, "sub": s}
def trys(t, s=""): return {"type": "try", "text": t, "sub": s}
def add(kind, topic, kicker, hook_type, slides, send, caption, tags, badge=""):
    posts.append({"kind": kind, "topic": topic, "kicker": kicker, "hook_type": hook_type, "slides": slides + [CTA], "send": send, "caption": caption, "hashtags": BASE_TAGS + tags})

# ---------------------------------------------------------------- situations
for kk, K in KINDS.items():
    for si, sit in enumerate(K["sits"]):
        s, S = sit["s"], cap(sit["s"])
        hooks = list(sit["h"]) + [(t, tpl) for t, tpl in K["templates"]] + GLOBAL_TEMPLATES
        for v, (htype, tpl) in enumerate(hooks):
            r = random.Random(f"{kk}-{si}-{v}")
            n = 4 if (v % 2 == 0 and "{n}" in tpl) else 3
            text = tpl.format(n=n, s=s, S=S)
            m = re.match(r"^(\d+)\s", text.replace("*", ""))
            if m: n = max(3, min(5, int(m.group(1))))
            chosen = [sit["tips"][v % 2]] + ([sit["tips"][(v + 1) % 2]] if n >= 4 else [])
            pool = [t for t in K["tips"] if t not in chosen]; r.shuffle(pool); chosen += pool[: n - len(chosen)]
            r.shuffle(chosen[1:]) if False else None
            slides = [hook(text, r.choice(K["subs"]), r.choice(BADGES) if r.random() < 0.25 else "", sit["art"])] + [point(a, b) for a, b in chosen]
            if n == 3 and r.random() < 0.6: slides.append(line(*r.choice(K["lines"])))
            tr = sit["tr"] if v % 3 == 0 else r.choice(K["tries"]); slides.append(trys(*tr))
            add(kk, sit["t"], r.choice(K["kicker"]), htype, slides, "Send this to " + sit["send"] + ".", r.choice(CAPTION_OPENERS) + " " + sit["q"], K["tags"])
        # a checklist post per situation
        r = random.Random(f"{kk}-{si}-list")
        items = [a for a, _ in sit["tips"]] + [a for a, _ in r.sample(K["tips"], 3)]
        add(kk, sit["t"] + " checklist", r.choice(K["kicker"]), "list",
            [hook(f"*{S}*: a quick checklist to save", r.choice(K["subs"]), "Save this", sit["art"]), {"type": "list", "title": "Your checklist", "items": items}, trys(*sit["tr"])],
            "Send this to " + sit["send"] + ".", "Screenshot the checklist for later. " + sit["q"], K["tags"])

# ---------------------------------------------------------------- myths
MYTH_TRIES = {"fruit": ("Pair your next fruit with *a protein*.", "Notice how full you feel."), "sugar": ("Flip over *one sugar-free* food you own.", "Find Total Carbohydrate."),
  "grains": ("Compare *two breads or rices* by label.", "Slice for slice, cup for cup."), "labels": ("Read the *back of one box* tonight.", "Ignore the front."),
  "veg": ("Fill *half your plate* with vegetables tonight.", "Then add the rest."), "drinks": ("Read the label on *one drink* you have.", "Check the servings per bottle."),
  "general": ("Pick *one myth* you believed and check it.", "The label settles most of them.")}
for i, (c, m, f) in enumerate(MYTHS):
    for v in range(2):
        h = SINGLE_MYTH_HOOKS[(i + v) % len(SINGLE_MYTH_HOOKS)].format(m=m.rstrip("."))
        add("myths", m.rstrip("."), "Myth vs fact", "myth",
            [hook(h, ["Here is what the label says.", "Let's check it.", "The facts are simpler."][(i + v) % 3]), {"type": "myth", "myth": m, "fact": f},
             line(*[("The label *settles it*.", "Check Total Carbohydrate."), ("Facts beat *food rules*.", "Every product is different.")][(i + v) % 2]), trys(*MYTH_TRIES[c])],
            "Send this to someone who still believes this one.", "Food rules get passed around a lot. Which myth did you grow up with?", ["diabetesmyths", "carbcounting"])
cats = collections.defaultdict(list)
for c, m, f in MYTHS: cats[c].append((m, f))
for c, items in cats.items():
    cname = MYTH_CATS[c]
    for t, tpl in enumerate(MYTH_TEMPLATES):
        trio = [items[(t * 2 + k) % len(items)] for k in range(3)]
        if len({x[0] for x in trio}) < 3: continue
        add("myths", f"{cap(cname)} myths", "Myth vs fact", "myth",
            [hook(tpl.format(c=cname, C=cap(cname)), ["Number 2 is the sneaky one.", "How many did you believe?", "Swipe for the facts."][t % 3])] + [{"type": "myth", "myth": a, "fact": b} for a, b in trio] + [trys(*MYTH_TRIES[c])],
            "Send this to someone who still repeats these.", "Which of these did you hear growing up?", ["diabetesmyths", "carbcounting"])

# ---------------------------------------------------------------- labels
for name, short, art, rows, tr in LABEL_PRODUCTS:
    for v, tpl in enumerate(LABEL_HOOKS):
        slides = [hook(tpl.format(n=len(rows), s=short), ["Turn the package around.", "Skip the front. Start here.", "Takes less than a minute.", "Save this for your next shop."][v], "Label 101" if v == 0 else "", art)]
        slides += [{"type": "label", "row": rw, "title": f"{k + 1}. {t}", "body": b} for k, (rw, t, b) in enumerate(rows)]
        slides.append(trys(tr, "Keep the one that fits your target." if "ompare" in tr else "Now you know."))
        add("basics", f"Reading {short} label", "Label basics", "list", slides, "Send this to someone who just started reading labels.", f"The front of the package is the pitch. The back is the facts. What do you check first on {short}?", ["nutritionlabel", "carbcounting"])
    add("basics", f"Before you buy {short}", "Label basics", "list",
        [hook(f"Before you buy *{short}*: {len(rows)} quick checks", "Save this for your next shop.", "Save this", art), {"type": "list", "title": "Check these", "items": [t for _, t, _ in rows]}, trys(tr)],
        "Send this to the person who does your grocery runs.", f"Do you read the label on {short}?", ["nutritionlabel", "grocerytips"])
for topic, h, rows, tr in LABEL_LESSONS:
    for v in range(2):
        hh = h if v == 0 else "Label 101: " + topic.lower()
        slides = [hook(hh if v == 0 else hh[:1].upper() + hh[1:], "Read this once, use it forever." if v == 0 else "Quick lesson, big help.", "Label 101", "label")] + [{"type": "label", "row": rw, "title": t, "body": b} for rw, t, b in rows] + [trys(tr)]
        add("basics", topic, "Label basics", "howto", slides, "Send this to someone learning to read labels.", "The label is easier than it looks. What confused you first?", ["nutritionlabel", "carbcounting"])

# ---------------------------------------------------------------- sourced numbers
F = {f[0]: dict(zip(["key", "name", "short", "portion", "carbs", "fiber", "art", "group", "src"], f)) for f in FOODS}
def phr(f): return (f["portion"] + " " + f["name"]).replace("1 1", "1 1")
def fib(f):
    if f["fiber"] is None: return ""
    return "With under 1 g of fiber." if f["fiber"] < 1 else f"Plus about {round(f['fiber'])} g of fiber."
def stat(f, sub=None): return {"type": "stat", "value": f"{f['carbs']} g", "label": "carbs in " + phr(f), "sub": fib(f) if sub is None else sub, "source": f["src"], "art": f["art"] or "none"}
for i, f in enumerate(FOODS):
    f = F[f[0]]
    for v, tpl in enumerate(STAT_HOOKS):
        slides = [hook(tpl.format(p=f["portion"], n=f["name"], N=cap(f["short"])), ["Swipe for the number.", "Most people guess low.", "The answer is on the label.", "Read it once, remember it."][v], "", f["art"] or "plate"), stat(f),
                  point(*GROUP_POINTS[f["group"]][v % 2]), trys(GROUP_TRIES[f["group"]])]
        add("crazy" if v == 1 else "swaps", f"Carbs in {f['short']}", "Know the number", "question", slides, "Send this to someone who eats this every week.",
            "Numbers make portions easier to see. Did this one surprise you?", ["carbcounting", "nutritionfacts"])
for i, (a, b) in enumerate(VERSUS_PAIRS):
    A, B = F[a], F[b]
    for v in range(2):
        tpl = VERSUS_HOOKS[(i + v) % len(VERSUS_HOOKS)]
        if len(tpl.format(a=A["short"], b=B["short"], A=A["short"], B=B["short"]).replace("*", "").split()) > 11: tpl = VERSUS_HOOKS[1] if v == 0 else "Same plate, two picks: *{a} or {b}*"
        fa, fb = A["fiber"], B["fiber"]
        if fa is not None and fb is not None and abs(fa - fb) >= 1.5:
            hi = A if fa > fb else B; pt = point("Look at the fiber too", f"{cap(hi['short'])} brings more fiber per serving.")
        else: pt = point("Both can fit", "The portion you choose matters more than the pick.")
        slides = [hook(tpl.format(a=A["short"], b=B["short"], A=cap(A["short"]), B=cap(B["short"])), "Swipe for both numbers.", "", A["art"] or "plate"), stat(A), stat(B), pt,
                  line("Both can fit. *The portion decides*.", "Compare once, then enjoy."), trys(GROUP_TRIES[A["group"]])]
        add("versus", f"{cap(A['short'])} vs {B['short']}", "This vs that", "swap", slides, "Send this to someone who always picks one of these.", "Which one is on your plate more often?", ["foodswaps", "carbcounting"])
CRAZY = [
 ("A bagel has the carbs of *more than 4 slices* of bread", "bagel", "whitebread", ("Same bread family. *Very different numbers*.", "Size is the portion.")),
 ("A can of cola has the carbs of *3 slices of bread*", "cola", "whitebread", ("Drinks count *too*.", "They just go down faster.")),
 ("A cup of grape juice: the carbs of *more than 2 oranges*", "grapejuice", "orange", ("Whole fruit keeps *the fiber*.", "Juice leaves it behind.")),
 ("A cup of orange juice has *more carbs* than a medium orange", "oj", "orange", ("Same fruit. *Different glass*.", "Fiber stays in the whole fruit.")),
 ("A large potato can carry *far more carbs* than a medium one", "bigpotato", "potato", ("Size is *the portion*.", "Pick the smaller one.")),
 ("A cup of apple juice has *more carbs* than an apple", "applejuice", "apple", ("Whole fruit keeps *the fiber*.", "Juice leaves most of it.")),
 ("3 cups of popcorn: *less than half* the carbs of rice", "popcorn", "whiterice", ("Volume isn't *the whole story*.", "Grams are.")),
 ("A mango carries *more carbs* than a banana", "mango", "banana", ("Fruit varies *a lot*.", "Size and type matter.")),
 ("Quinoa still has *39 g of carbs* per cup", "quinoa", "whiterice", ("Grains are *carb foods*.", "Even the trendy ones.")),
 ("A sweet potato has *fewer carbs* than a baked potato", "sweetpotato", "potato", ("Both can fit. *Portions decide*.", "Size matters most.")),
 ("Whole wheat spaghetti has *more than twice the fiber*", "wwspaghetti", "spaghetti", ("Fiber is *part of the total*.", "Compare both lines.")),
]
for i, (h, a, b, ln) in enumerate(CRAZY):
    A, B = F[a], F[b]
    for v in range(2):
        hh = h if v == 0 else f"{cap(A['short'])} vs {B['short']}: *guess first*"
        add("crazy", f"{cap(A['short'])} vs {B['short']}", "Wild food facts", "callout",
            [hook(hh, ["This one surprises people.", "Swipe for the numbers."][v], "", A["art"] or "plate"), stat(A), stat(B), line(*ln), trys(GROUP_TRIES[A["group"]])],
            "Send this to someone who would not believe this.", "Did this one surprise you? Tell us below.", ["foodfacts", "carbcounting"])
FIBER = [("blackbeans", "1 cup of black beans has *15 g of fiber*", "fiber in 1 cup cooked black beans", "Out of 41 g of total carbs."), ("raspberries", "Raspberries pack *8 g of fiber* in a cup", "fiber in 1 cup of raspberries", "Out of 15 g of total carbs.")]
for key, h, lab, sub in FIBER:
    f = F[key]
    for v in range(2):
        add("crazy", f"Fiber in {f['short']}", "Wild food facts", "callout",
            [hook(h if v == 0 else "Fiber check: " + h[:1].lower() + h[1:], "Fiber is part of Total Carbohydrate.", "", f["art"]),
             {"type": "stat", "value": f"{round(f['fiber'])} g", "label": lab, "sub": sub, "source": f["src"], "art": f["art"]}, point(*GROUP_POINTS[f["group"]][v]), trys(GROUP_TRIES[f["group"]])],
            "Send this to someone who loves fiber facts.", "Did you know this one?", ["fiber", "carbcounting"])
SAUCE = [("ketchup", "Ketchup has *4 g of carbs* per tablespoon", "Four tablespoons add up to about 16 g."), ("hoisin", "Hoisin sauce: *7 g of carbs* per tablespoon", "Three tablespoons add up to about 21 g.")]
for key, h, sub in SAUCE:
    f = F[key]
    for v in range(2):
        add("crazy", f"Carbs in {f['short']}", "Wild food facts", "callout",
            [hook(h if v == 0 else "Sauce check: " + h[:1].lower() + h[1:], "The carbs nobody counts.", "", "none"), stat(f, sub), point(*GROUP_POINTS["sauce"][v]), trys(GROUP_TRIES["sauce"])],
            "Send this to the person who loves extra sauce.", "Which sauce do you use most?", ["foodfacts", "carbcounting"])
GROUPS15 = [("What *15 g of carbs* actually looks like", ["orange", "raspberries", "blackberries", "roll"]), ("Foods with about *12 to 13 g* of carbs", ["whitebread", "wwbread", "strawberries", "milk"]),
            ("Foods with about *20 g* of carbs", ["apple", "popcorn", "blueberries", "sweetpotato"])]
for h, keys in GROUPS15:
    for v in range(2):
        add("crazy", h.replace("*", ""), "Wild food facts", "list",
            [hook(h if v == 0 else "Save this: " + h[:1].lower() + h[1:], "Same carbs, very different foods.", "Save this", F[keys[0]]["art"])] + [stat(F[k]) for k in keys] + [trys("Pick *one food* from this list for your next snack.", "Read its label at home.")],
            "Send this to someone learning to count carbs.", "Which of these surprised you?", ["carbcounting", "foodfacts"])

# ---------------------------------------------------------------- relatable
for i, (h1, h2, topic, pts, tr, send, q) in enumerate(RELATABLE):
    for v, h in enumerate([h1, h2]):
        slides = [hook(h, ["If you know, you know.", "Tag someone who gets it.", "We have all been there."][(i + v) % 3], "", ["plate", "box", "drink", "bread"][i % 4])] + [point(a, b) for a, b in pts]
        if v == 1: slides.append(line("You are *not the only one*.", "Promise."))
        slides.append(trys(tr))
        add("relatable", topic, "Real talk", "callout", slides, "Send this to " + send + ".", "We have all been there. " + q, ["diabeteslife", "relatable"])

# ---------------------------------------------------------------- label claims
for i, (c, mean, check, tr) in enumerate(CLAIMS):
    for v, tpl in enumerate(CLAIM_HOOKS):
        add("claims", f"{c} on the label", "Label claims", "myth",
            [hook(tpl.format(c=c), ["The front is the pitch.", "Swipe before you buy.", "Read the back first."][v], "", "box"), point("What it means", mean), point("What to check", check),
             {"type": "label", "row": "carbs", "title": "Then read the back", "body": "Total Carbohydrate tells the real story."}, trys(tr)],
            "Send this to someone who trusts the front of the box.", f"Do you trust the word {c.lower()} on a package?", ["nutritionlabel", "foodlabels"])
for v in range(4):
    picks = [CLAIMS[(v * 3 + k) % len(CLAIMS)][0] for k in range(5)]
    add("claims", "Front-of-box words", "Label claims", "list",
        [hook(["Front-of-box words to *double-check*", "5 package words that *don't tell you carbs*", "Before you trust *the front of the box*", "Package words, *decoded*"][v], "Swipe for what they mean.", "Save this", "box"),
         {"type": "list", "title": "Double-check these", "items": picks}, {"type": "label", "row": "carbs", "title": "Then read the back", "body": "Total Carbohydrate tells the real story."}, trys("Read the *back of one box* tonight.", "Ignore the front.")],
        "Send this to someone who shops by the front of the box.", "Which package word fools you most?", ["nutritionlabel", "foodlabels"])

# ---------------------------------------------------------------- app
APP_SIT_TIPS = {"the cereal aisle": (("Serving sizes vary", "Cereal servings differ from box to box. The label tells you."), "Compare *two cereals* on your next trip."),
 "your pantry": (("Start with your staples", "Check the foods you eat most first."), "Check *three pantry staples* this week."),
 "shopping for a parent": (("Their targets, not yours", "Targets differ by person. Use theirs."), "Ask your parent for *their targets*."),
 "snack time": (("Snacks have servings too", "Bags and bars often hold more than one serving."), "Check *one snack* before you open it."),
 "a new product": (("New product, new label", "Even similar products can differ a lot."), "Read the label on *one new product* this week."),
 "the first weeks": (("One food at a time", "Learning your usual foods first keeps it simple."), "Check *one food* you eat every day.")}
APP_Q = {"the cereal aisle": "Standing in the cereal aisle?", "your pantry": "Going through your pantry?", "shopping for a parent": "Shopping for a parent?",
         "snack time": "Snack time?", "a new product": "Trying a new product?", "the first weeks": "In your first weeks?"}
APP_COMPAT = [[0, 1, 2, 3, 4, 5], [0, 1, 3, 4, 5], [2, 5], [1, 4, 0], [0, 2, 4], [2], [0, 3, 4], [5, 1], [5], [5]]
for i, (ft, fb, at, ab, verdict, prod, por) in enumerate(APP_FEATURES):
    for j in APP_COMPAT[i]:
        prep, s = APP_SITUATIONS[j]; (pt, tr) = APP_SIT_TIPS[s]; ph = APP_PHRASES[i]
        for v, h in enumerate([f"*{ph}* {prep}", f"{APP_Q[s]} *{ph}*."]):
            add("app", f"{ft}: {s}", "Inside the app", "callout",
                [hook(h, ["Coming soon on the App Store.", "Here is how it works."][v], "", "phone"), point(ft, fb), point(*pt), {"type": "app", "title": at, "body": ab, "verdict": verdict, "product": prod, "portion": por}, trys(tr)],
                "Send this to someone who reads every label.", f"{ft} is one part of Sopiva. What would you check first?", ["diabetesapp", "carbcounting"])

# ---------------------------------------------------------------- checks
BANNED = re.compile(r"\b(safe|unsafe|allowed|forbidden|cheat\w*|bad|guilt\w*|healthy|unhealthy|healthier|junk|poor|worst|avoid\w*|harmful|toxic|dangerous|approved|recommended|superfood\w*|detox\w*|miracle|guarantee\w*)\b", re.I)
CLAIM = re.compile(r"\b(controls?|controlling|manag(e|es|ed|ing)|treats?|treating|treatment|cur(e|es|ed|ing)|prevents?|preventing|revers(e|es|ed|ing)|heals?|dose|dosing|lowers?\s+(your\s+)?(blood|glucose|a1c|sugar)|spike[- ]free|won'?t\s+spike|no\s+spikes?)\b", re.I)
CAUTION = re.compile(r"\b(blood sugar|glucose|insulin|a1c|spikes?|dietitian|doctor|clinically|weight loss|lose weight)\b", re.I)
HYPE = re.compile(r"\b(unlock\w*|journey|game[- ]?changer|hack\w*|level up|mindset|let that sink in|read that again|here'?s the thing)\b", re.I)
NUM = re.compile(r"\d+(\.\d+)?\s?(g|grams|mg|calories|kcal|%)\b", re.I)
def stext(s): return " ".join(str(s.get(k, "")) for k in ["text", "sub", "title", "body", "label", "value", "from", "to", "note", "myth", "fact", "badge"]) + " " + " ".join(s.get("items", []))
problems = collections.Counter(); examples = {}
for p in posts:
    for s in p["slides"]:
        if s["type"] == "cta": continue
        t = stext(s)
        for nm, rx in [("banned", BANNED), ("claim", CLAIM), ("caution", CAUTION), ("hype", HYPE)]:
            m = rx.search(t)
            if m: problems[nm + ":" + m.group(0).lower()] += 1; examples.setdefault(nm + ":" + m.group(0).lower(), t[:120])
        if "—" in t or "!" in t: problems["punct"] += 1; examples.setdefault("punct", t[:120])
        if re.search(r"\b[A-Z]{5,}\b", t.replace("*", "")): problems["caps"] += 1; examples.setdefault("caps", t[:120])
        if not any(x.get("source") for x in p["slides"]) and s["type"] not in ("label", "app") and NUM.search(t): problems["number"] += 1; examples.setdefault("number", t[:120])
        if s["type"] == "hook" and len(s["text"].replace("*", "").split()) > 12: problems["longhook"] += 1; examples.setdefault("longhook", s["text"])
    for k in ("caption", "send"):
        m = BANNED.search(p[k]) or CLAIM.search(p[k])
        if m: problems["meta:" + m.group(0)] += 1; examples.setdefault("meta:" + m.group(0), p[k])
    if len(p["send"].split()) > 13: problems["longsend"] += 1; examples.setdefault("longsend", p["send"])
# unique hooks
seen = {}; dups = 0; out = []
for p in posts:
    h = p["slides"][0]["text"].replace("*", "").lower().strip()
    if h in seen: dups += 1; continue
    seen[h] = 1; out.append(p)
print("posts:", len(posts), "after dedupe:", len(out), "dup hooks dropped:", dups)
print("problems:", dict(problems))
for k, v in examples.items(): print("  e.g.", k, "->", v)
random.Random(20261128).shuffle(out)
for i, p in enumerate(out): p["id"] = f"SP-{i + 1:04d}"; p.update({k: p.pop(k) for k in ["kind", "topic", "kicker", "hook_type", "slides", "send", "caption", "hashtags"]})
print("by kind:", dict(collections.Counter(p["kind"] for p in out)))
if "--write" in sys.argv:
    json.dump([{"id": p["id"], **{k: v for k, v in p.items() if k != "id"}} for p in out], open("content/sopiva-posts.json", "w"), ensure_ascii=False, indent=1)
    with open("content/sopiva-posts.csv", "w", newline="") as fh:
        w = csv.writer(fh); w.writerow(["post", "type", "graphic", "a", "b", "c", "d", "e", "f"])
        for p in out:
            pid = p["id"]
            for k in ["id", "kind", "kicker"]: w.writerow([pid, k, "", p[k]])
            for s in p["slides"]:
                t = s["type"]; art = s.get("art", "") if s.get("art") not in (None, "none") else ""
                parts = {"hook": [s.get("text"), s.get("sub"), s.get("badge")], "point": [s.get("title"), s.get("body")], "stat": [s.get("value"), s.get("label"), s.get("sub"), s.get("source")],
                         "label": [s.get("row"), s.get("title"), s.get("body")], "myth": [s.get("myth"), s.get("fact")], "list": [s.get("title")] + s.get("items", [])[:5],
                         "try": [s.get("text"), s.get("sub")], "line": [s.get("text"), s.get("sub")], "app": [s.get("title"), s.get("body"), s.get("verdict"), s.get("product"), s.get("portion")], "cta": []}[t]
                if t == "cta": continue
                w.writerow([pid, t, art] + [x or "" for x in parts])
            w.writerow([pid, "send", "", p["send"]]); w.writerow([pid, "caption", "", p["caption"]]); w.writerow([pid, "hashtags", "", ", ".join(p["hashtags"])])
    print("written")
