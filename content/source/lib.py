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
