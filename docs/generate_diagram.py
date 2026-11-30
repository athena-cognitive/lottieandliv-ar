"""Generate the LottieAndLiv x Anthropic x MindAR architecture diagram (PNG).
Run: python3 docs/generate_diagram.py  ->  docs/anthropic-ar-architecture.png
"""
from PIL import Image, ImageDraw, ImageFont

W, H = 1760, 1240
BG = (250, 248, 244)
INK = (38, 38, 42)
MUTED = (105, 105, 112)

FB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FR = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
def font(path, size): return ImageFont.truetype(path, size)
TITLE = font(FB, 44); H2 = font(FB, 27); BODY = font(FR, 22); SMALL = font(FR, 19); TAG = font(FB, 21)

img = Image.new("RGB", (W, H), BG)
d = ImageDraw.Draw(img)

def box(x, y, w, h, fill, outline, title, lines, title_color=None):
    d.rounded_rectangle([x, y, x + w, y + h], radius=18, fill=fill, outline=outline, width=3)
    d.text((x + w / 2, y + 16), title, font=H2, fill=title_color or INK, anchor="ma")
    ty = y + 58
    for ln in lines:
        d.text((x + w / 2, ty), ln, font=BODY, fill=MUTED, anchor="ma")
        ty += 30

def arrow(x1, y1, x2, y2, color=(70, 70, 78), width=5, dashed=False):
    if dashed:
        import math
        dist = math.hypot(x2 - x1, y2 - y1); steps = int(dist // 16)
        for i in range(steps):
            t0, t1 = i / steps, (i + 0.55) / steps
            d.line([x1 + (x2 - x1) * t0, y1 + (y2 - y1) * t0,
                    x1 + (x2 - x1) * t1, y1 + (y2 - y1) * t1], fill=color, width=width)
    else:
        d.line([x1, y1, x2, y2], fill=color, width=width)
    import math
    ang = math.atan2(y2 - y1, x2 - x1)
    for da in (2.65, -2.65):
        d.line([x2, y2, x2 + 17 * math.cos(ang + da), y2 + 17 * math.sin(ang + da)], fill=color, width=width)

def label(x, y, text, color=None):
    d.text((x, y), text, font=SMALL, fill=color or MUTED, anchor="ma")

# Title
d.text((W / 2, 30), "LottieAndLiv  ×  Anthropic  ×  MindAR", font=TITLE, fill=INK, anchor="ma")
d.text((W / 2, 88), "Personalized AR Christmas cards — architecture v1 (Nov 29, 2026)", font=BODY, fill=MUTED, anchor="ma")

# ---------- Phase A band ----------
d.rounded_rectangle([28, 138, W - 28, 560], radius=22, outline=(178, 60, 52), width=3)
d.text((52, 152), "PHASE A — SETUP · once, when the buyer personalizes the card", font=TAG, fill=(178, 60, 52), anchor="la")

box(52, 205, 360, 205, (255, 255, 255), (178, 60, 52), "1 · BUYER",
    ["Etsy order / setup page", "Recipient first name, age,", "language (FR·EN·ES·ZH),", "one or two details"])
box(492, 205, 400, 205, (255, 241, 230), (206, 128, 40), "2 · LOTTIE-LINKS SERVER",
    ["Flask on Cloud Run", "Holds the Anthropic API key", "(Secret Manager — never", "in the web page)"])
box(972, 205, 360, 205, (238, 240, 255), (84, 92, 178), "3 · ANTHROPIC API",
    ["Claude Haiku — standard", "Claude Sonnet — premium", "Returns a script (JSON):", "line + animation + effect"])
box(1412, 205, 296, 205, (235, 248, 238), (52, 128, 74), "4 · FIRESTORE",
    ["Script stored per", "card code + audio file", "Buyer approves text", "before it goes live"])
arrow(412, 307, 492, 307); arrow(892, 307, 972, 307); arrow(1332, 307, 1412, 307)

box(492, 448, 400, 92, (255, 255, 255), (206, 128, 40), "VOICE PIPELINE",
    ["Script → spoken audio (MP3)"])
arrow(692, 410, 692, 448, dashed=True)
arrow(1150, 500, 1412, 430, dashed=True)
label(1285, 500, "audio stored too", (52, 128, 74))

# ---------- Phase B band ----------
d.rounded_rectangle([28, 592, W - 28, 962], radius=22, outline=(36, 110, 128), width=3)
d.text((52, 606), "PHASE B — RECIPIENT · at scan time · instant · no live AI in v1", font=TAG, fill=(36, 110, 128), anchor="la")

box(52, 660, 320, 205, (255, 255, 255), (36, 110, 128), "5 · PRINTED CARD",
    ["Picture IS the code", "(hidden picture-QR +", "AR target image —", "both versions work)"])
box(452, 660, 400, 205, (232, 246, 250), (36, 110, 128), "6 · PHONE — AR PAGE",
    ["GitHub Pages (this repo)", "MindAR recognizes the card", "targets.mind · 16 targets", "→ fetches script by code"])
box(932, 660, 360, 205, (255, 255, 255), (36, 110, 128), "7 · AR SCENE PLAYS",
    ["Approved sprites + scene", "Character says the line", "(audio + speech bubble)", "Animation + effect in sync"])
box(1372, 660, 336, 205, (250, 240, 240), (150, 90, 90), "FALLBACK",
    ["No connection or no", "script? The card plays", "the existing standard", "scene + greeting"])
arrow(372, 762, 452, 762); arrow(852, 762, 932, 762); arrow(1292, 762, 1372, 762, dashed=True)
# fetch path from firestore down to AR page
arrow(1560, 410, 1560, 646, color=(52, 128, 74), dashed=True)
arrow(1560, 646, 700, 646, color=(52, 128, 74), dashed=True)
arrow(700, 646, 700, 660, color=(52, 128, 74))
label(1180, 624, "script + audio by card code", (52, 128, 74))

# ---------- Phase C band ----------
d.rounded_rectangle([28, 990, W - 28, 1204], radius=22, outline=(120, 90, 170), width=3)
d.text((52, 1004), "PHASE C — LATER · live interaction (v2, optional)", font=TAG, fill=(120, 90, 170), anchor="la")
d.text((52, 1048),
       "Child taps the character and answers → AR page → lottie-links server → Claude (in character, age-safe,",
       font=BODY, fill=MUTED, anchor="la")
d.text((52, 1082),
       "limited turns) → new line + animation command → the scene performs it. Claude only picks from the",
       font=BODY, fill=MUTED, anchor="la")
d.text((52, 1116),
       "animations and effects already built and approved — it never invents new movements.",
       font=BODY, fill=MUTED, anchor="la")
d.text((52, 1162),
       "Rule that never changes: AR scenes are designed one by one, with Flor's approval, before anything is built.",
       font=TAG, fill=(120, 90, 170), anchor="la")

img.save("/home/hatch/workspace/git-repos/lottieandliv-ar/docs/anthropic-ar-architecture.png")
print("saved", img.size)
