"""Draws stick-figure posture illustrations (correct vs incorrect) with Pillow.
No internet or external images needed. Used by the seed command and for the static HTML pages."""
import io
from PIL import Image, ImageDraw, ImageFont

W, H = 600, 420
BG = (11, 29, 58)
GRID = (20, 44, 84)
RED = (255, 90, 90)
GREEN = (0, 220, 170)
GREY = (120, 140, 170)

# Pose keys: head(centre), neck, mid (mid-spine), hip, knee, ankle, hand
POSES = {
    "standing": {
        "floor": 360, "extras": [],
        "good": dict(head=(300, 38), neck=(300, 70), mid=(300, 112), hip=(300, 160), knee=(300, 262), ankle=(300, 360), hand=(300, 175)),
        "bad": dict(head=(358, 62), neck=(325, 82), mid=(292, 118), hip=(300, 160), knee=(300, 262), ankle=(300, 360), hand=(325, 182)),
        "good_label": "Ears over shoulders over hips", "bad_label": "Forward head, rounded shoulders",
    },
    "squat": {
        "floor": 360, "extras": [],
        "good": dict(head=(336, 116), neck=(322, 142), mid=(281, 196), hip=(240, 252), knee=(338, 296), ankle=(288, 360), hand=(390, 160)),
        "bad": dict(head=(380, 152), neck=(352, 170), mid=(268, 192), hip=(225, 272), knee=(345, 305), ankle=(288, 360), hand=(405, 200)),
        "good_label": "Neutral spine, chest up", "bad_label": "Rounded back, leaning forward",
    },
    "plank": {
        "floor": 348, "extras": [],
        "good": dict(head=(525, 257), neck=(500, 262), mid=(400, 282), hip=(300, 301), knee=(200, 321), ankle=(100, 340), hand=(500, 346)),
        "bad": dict(head=(525, 257), neck=(500, 262), mid=(400, 300), hip=(300, 338), knee=(200, 334), ankle=(100, 340), hand=(500, 346)),
        "good_label": "One straight line, head to heels", "bad_label": "Hips sagging",
    },
    "sitting": {
        "floor": 360,
        "extras": [("line", (200, 262, 320, 262)), ("line", (205, 262, 205, 150)), ("line", (260, 262, 260, 360)),
                   ("line", (330, 215, 530, 215)), ("line", (510, 215, 510, 360))],
        "good": dict(head=(255, 108), neck=(250, 138), mid=(250, 195), hip=(250, 252), knee=(385, 252), ankle=(385, 358), hand=(335, 222)),
        "bad": dict(head=(322, 142), neck=(280, 150), mid=(222, 198), hip=(250, 252), knee=(385, 252), ankle=(385, 358), hand=(335, 225)),
        "good_label": "Back supported, screen at eye level", "bad_label": "Slouching, head pushed forward",
    },
    "deadlift": {
        "floor": 360, "extras": [("plate", (305, 330))],
        "good": dict(head=(348, 192), neck=(322, 196), mid=(262, 205), hip=(200, 215), knee=(255, 285), ankle=(262, 360), hand=(305, 330)),
        "bad": dict(head=(352, 240), neck=(330, 222), mid=(265, 175), hip=(205, 225), knee=(255, 285), ankle=(262, 360), hand=(305, 330)),
        "good_label": "Flat back, hinge at the hips", "bad_label": "Rounded lower back",
    },
}


def _lerp(a, b, t):
    return tuple(a[i] + (b[i] - a[i]) * t for i in range(len(a)))


def _blend(p1, p2, t):
    return {k: _lerp(p1[k], p2[k], t) for k in p1}


def _font(size):
    try:
        return ImageFont.load_default(size=size)
    except TypeError:  # very old Pillow
        return ImageFont.load_default()


def _draw_frame(key, pose, color, title, subtitle):
    spec = POSES[key]
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)
    for x in range(0, W, 40):
        d.line([(x, 0), (x, H)], fill=GRID)
    for y in range(0, H, 40):
        d.line([(0, y), (W, y)], fill=GRID)
    floor = spec["floor"]
    d.line([(20, floor), (W - 20, floor)], fill=GREY, width=4)
    for kind, data in spec["extras"]:
        if kind == "line":
            d.line(data, fill=GREY, width=6)
        elif kind == "plate":
            cx, cy = data
            d.ellipse([cx - 30, cy - 30, cx + 30, cy + 30], outline=GREY, width=8)
    p = {k: tuple(map(float, v)) for k, v in pose.items()}
    d.line([p["hip"], p["knee"], p["ankle"]], fill=color, width=12, joint="curve")
    d.line([p["ankle"], (p["ankle"][0] + 34, p["ankle"][1])], fill=color, width=10)
    d.line([p["hip"], p["mid"], p["neck"]], fill=color, width=14, joint="curve")
    d.line([p["neck"], p["hand"]], fill=color, width=9)
    for k in ("hip", "knee", "ankle", "mid", "neck", "hand"):
        x, y = p[k]
        d.ellipse([x - 7, y - 7, x + 7, y + 7], fill=(255, 255, 255))
    hx, hy = p["head"]
    d.ellipse([hx - 24, hy - 24, hx + 24, hy + 24], fill=color)
    d.text((24, 18), title, fill=color, font=_font(30))
    d.text((24, 56), subtitle, fill=(220, 230, 245), font=_font(20))
    return img


def _png(img):
    buf = io.BytesIO()
    img.save(buf, "PNG")
    return buf.getvalue()


def make_png(key, kind):
    """kind = 'good' or 'bad'. Returns PNG bytes."""
    spec = POSES[key]
    good = kind == "good"
    return _png(_draw_frame(key, spec[kind], GREEN if good else RED,
                            "CORRECT" if good else "INCORRECT", spec[kind + "_label"]))


def make_gif(key):
    """Animated GIF that morphs the incorrect pose into the correct one and back."""
    spec = POSES[key]
    steps = 10
    ts = [0] * 4 + [i / steps for i in range(1, steps + 1)] + [1] * 6 + [1 - i / steps for i in range(1, steps)]
    frames = []
    for t in ts:
        pose = _blend(spec["bad"], spec["good"], t)
        color = tuple(int(c) for c in _lerp(RED, GREEN, t))
        title = "CORRECT" if t > 0.5 else "FIX YOUR FORM"
        sub = spec["good_label"] if t > 0.5 else spec["bad_label"]
        frames.append(_draw_frame(key, pose, color, title, sub).convert("P", palette=Image.ADAPTIVE))
    buf = io.BytesIO()
    frames[0].save(buf, "GIF", save_all=True, append_images=frames[1:], duration=90, loop=0)
    return buf.getvalue()
