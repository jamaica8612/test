#!/usr/bin/env python3
"""놀이방 QR 카드 생성기.  사용: python3 make_qr.py [URL]
필요: pip install segno pillow,  한글 폰트(나눔고딕)."""
import sys, os, segno
from PIL import Image, ImageDraw, ImageFont
URL = sys.argv[1] if len(sys.argv) > 1 else \
    "https://claude-tablet-game-hospitali.growing-2uu.pages.dev/play.html"
NANUM_B = "/usr/share/fonts/truetype/nanum/NanumGothicBold.ttf"
ROUND_B = "/usr/share/fonts/truetype/nanum/NanumSquareRoundB.ttf"
def F(p, s):
    try: return ImageFont.truetype(p, s)
    except Exception: return ImageFont.load_default()
q = segno.make(URL, error='h'); q.save("_t.png", scale=12, border=4, dark="#ff5c8a", light="#fff")
qr = Image.open("_t.png").convert("RGB"); qw, qh = qr.size; os.remove("_t.png")
W = qw + 140; top, bottom = 180, 96; H = qh + top + bottom
c = Image.new("RGB", (W, H), "#fff0f7"); d = ImageDraw.Draw(c)
d.rounded_rectangle([16, 16, W-16, H-16], radius=40, outline="#ffc4df", width=6)
def ctr(y, t, f, fill):
    bb = d.textbbox((0, 0), t, font=f); d.text(((W-(bb[2]-bb[0]))//2, y), t, font=f, fill=fill)
ctr(40, "연아의 놀이방", F(ROUND_B, 52), "#ff5c8a")
ctr(112, "QR 찍고 깜냥이랑 놀자!", F(NANUM_B, 26), "#9b6bd6")
c.paste(qr, ((W-qw)//2, top))
ctr(top+qh+24, URL.replace("https://", ""), F(NANUM_B, 17), "#b06a9a")
for x, y, r in [(150, 66, 9), (W-150, 66, 9)]:
    d.ellipse([x-r, y-r, x, y+2], fill="#ff8fb0"); d.ellipse([x, y-r, x+r, y+2], fill="#ff8fb0")
    d.polygon([(x-r, y-2), (x+r, y-2), (x, y+r+2)], fill="#ff8fb0")
c.save("qr-놀이방.png"); print("saved qr-놀이방.png", c.size)
