# Helpers for hand-written Sopiva posts. Each post: hook + 6 to 8 content slides + try (+ closing slide added by the tool).
US = "Source: USDA FoodData Central"
FS = "Source: USDA data via fatsecret"
MD = "Source: Medtronic Diabetes holiday carb list"
FDA = "Source: U.S. Food and Drug Administration"
CDC = "Source: CDC carb choices list"
ADA = "Source: American Diabetes Association"
MSU = "Source: Michigan State University Extension"
TAMU = "Source: Texas A&M AgriLife Extension"
MICH = "Source: Michigan Medicine carb list"
UMASS = "Source: UMass Memorial Diabetes Center"
FDAF = "Source: FDA raw fruits nutrition poster"
FDAV = "Source: FDA raw vegetables nutrition poster"
UCSF = "Source: UCSF Diabetes Teaching Center"
UNL = "Source: Nebraska Extension"
CODES = {"US": US, "FS": FS, "MD": MD, "FDA": FDA, "CDC": CDC, "ADA": ADA, "MSU": MSU, "TAMU": TAMU, "MICH": MICH,
         "UMASS": UMASS, "FDAF": FDAF, "FDAV": FDAV, "UCSF": UCSF, "UNL": UNL}

POSTS = []

def H(text, sub="", art="", badge=""): return {"type": "hook", "text": text, "sub": sub, "art": art, "badge": badge}
def S(value, label, sub="", src=US, art=""): return {"type": "stat", "value": value, "label": label, "sub": sub, "source": src, "art": art}
def SW(a, av, b, bv, note="", src=US): return {"type": "swap", "from": a, "from_value": av, "to": b, "to_value": bv, "note": note, "source": src}
def L(row, title, body): return {"type": "label", "row": row, "title": title, "body": body}
def M(myth, fact): return {"type": "myth", "myth": myth, "fact": fact}
def P(title, body, art=""): d = {"type": "point", "title": title, "body": body}; d.update({"art": art} if art else {}); return d
def LI(title, *items): return {"type": "list", "title": title, "items": list(items)}
def LN(text, sub=""): return {"type": "line", "text": text, "sub": sub}
def T(text, sub=""): return {"type": "try", "text": text, "sub": sub}
def A(title, body, verdict="good", product="Sample oat cereal", portion="½ cup"): return {"type": "app", "title": title, "body": body, "verdict": verdict, "product": product, "portion": portion}

def post(kind, topic, kicker, slides, send, caption, tags):
    POSTS.append({"kind": kind, "topic": topic, "kicker": kicker, "slides": slides, "send": send, "caption": caption, "hashtags": ["diabetes", "type2diabetes", "prediabetes"] + tags})


def _src(x): x = x.strip(); return CODES.get(x, x) if x else US

def parse_txt(text, origin=""):
    """Compact format. A post starts with '@ kind | topic | kicker'. Slide lines:
    h hook | sub | art | badge      s value | label | sub | SRC | art     w from | from value | to | to value | note | SRC
    l row | title | body            m myth | fact                          p title | body | art
    i title | item; item; item      n statement | sub                      t try | sub
    a title | body | good/fair | product | portion
    Meta: > send line   c caption   # tag, tag"""
    cur = None
    def flush():
        if cur: post(cur["kind"], cur["topic"], cur["kicker"], cur["slides"], cur.get("send", ""), cur.get("caption", ""), cur.get("tags", []))
    for ln, raw in enumerate(text.splitlines(), 1):
        line = raw.strip()
        if not line or line.startswith("//"): continue
        key, _, rest = line.partition(" ")
        f = [x.strip() for x in rest.split("|")]
        g = lambda i: f[i] if i < len(f) else ""
        if key == "@":
            flush(); cur = {"kind": g(0), "topic": g(1), "kicker": g(2), "slides": []}; continue
        if cur is None: raise ValueError(f"{origin}:{ln} line before first post")
        sl = cur["slides"]
        if key == "h": sl.append(H(g(0), g(1), g(2), g(3)))
        elif key == "s": sl.append(S(g(0), g(1), g(2), _src(g(3)), g(4)))
        elif key == "w": sl.append(SW(g(0), g(1), g(2), g(3), g(4), _src(g(5))))
        elif key == "l": sl.append(L(g(0), g(1), g(2)))
        elif key == "m": sl.append(M(g(0), g(1)))
        elif key == "p": sl.append(P(g(0), g(1), g(2)))
        elif key == "i": sl.append(LI(g(0), *[x.strip() for x in g(1).split(";") if x.strip()]))
        elif key == "n": sl.append(LN(g(0), g(1)))
        elif key == "t": sl.append(T(g(0), g(1)))
        elif key == "a": sl.append(A(g(0), g(1), g(2) or "good", g(3) or "Sample oat cereal", g(4) or "½ cup"))
        elif key == ">": cur["send"] = rest.strip()
        elif key == "c": cur["caption"] = rest.strip()
        elif key == "#": cur["tags"] = [x.strip() for x in rest.split(",") if x.strip()]
        else: raise ValueError(f"{origin}:{ln} unknown line type {key!r}")
    flush()


def closeup(kind, name, art, portion, carbs, fiber, src, hook, sub, cmp, t1, t2, pair, tr, trs, send, cap, tags):
    """One food, 9 slides: hook, carbs, carb choices, fiber (or size note), swap, two tips, pairing line, try."""
    ch = round(carbs / 15 * 2) / 2
    slides = [H(hook, sub, art, "Food close-up"), S(f"{carbs:g} g", f"carbs in {portion}", "", src, art)]
    if carbs >= 8:
        slides.append(S(f"{ch:g}", f"carb choice{'' if ch == 1 else 's'} in {portion}", "One carb choice is 15 g.", CDC))
    else:
        slides.append(S("under ½", f"carb choice in {portion}", "One carb choice is 15 g.", CDC))
    if fiber is None:
        slides.append(P("Sizes vary", f"The number above is for {portion}. Bigger servings scale up from there."))
    else:
        slides.append(S(f"{fiber:g} g", "fiber in the same portion", "More fiber usually means a fuller, slower meal." if fiber >= 3 else "Add fiber from vegetables or beans alongside.", src))
    slides += [SW(*cmp), P(*t1), P(*t2), LN(pair, ""), T(tr, trs)]
    post(kind, f"{name}, up close", "Food close-up", slides, send, cap, tags)
