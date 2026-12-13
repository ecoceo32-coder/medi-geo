from PIL import Image, ImageDraw, ImageFont

W, H = 1200, 630
BG = "work/medi-geo-dist/og-bg.png"
OUT = "work/medi-geo-dist/og-image.jpg"

F = "work/kdh/fonts/Pretendard-%s.otf"
def font(weight, size):
    return ImageFont.truetype(F % weight, size)

base = Image.open(BG).convert("RGB")
# cover-crop to 1200x630
sw, sh = base.size
scale = max(W / sw, H / sh)
base = base.resize((round(sw * scale), round(sh * scale)), Image.LANCZOS)
left = (base.width - W) // 2
top = (base.height - H) // 2
base = base.crop((left, top, left + W, top + H))

# light white veil on the left so text stays crisp over the artwork
veil = Image.new("L", (W, H), 0)
vd = ImageDraw.Draw(veil)
for x in range(W):
    # 235 alpha at x=0 fading to 0 at x=900
    a = max(0, int(235 * (1 - x / 900)))
    vd.line([(x, 0), (x, H)], fill=a)
white = Image.new("RGB", (W, H), (255, 255, 255))
base = Image.composite(white, base, veil)

img = base.copy()
d = ImageDraw.Draw(img)

BLUE_DARK = (3, 105, 161)
INK = (12, 42, 74)
INK_SOFT = (62, 90, 120)
TEAL = (13, 148, 136)
MUTED = (90, 107, 128)

X = 78

# --- brand row -------------------------------------------------------
# logo mark: rounded blue square with the site's M-ish mark
ms = 46
mx, my = X, 72
d.rounded_rectangle([mx, my, mx + ms, my + ms], radius=13, fill=(2, 132, 199))
d.line([(mx + 11, my + 32), (mx + 11, my + 19)], fill=(255, 255, 255), width=4)
d.line([(mx + 11, my + 19), (mx + 23, my + 27)], fill=(255, 255, 255), width=4)
d.line([(mx + 23, my + 27), (mx + 35, my + 19)], fill=(255, 255, 255), width=4)
d.line([(mx + 35, my + 19), (mx + 35, my + 32)], fill=(255, 255, 255), width=4)
d.line([(mx + 16, my + 39), (mx + 30, my + 39)], fill=(183, 247, 231), width=4)

fb = font("Bold", 33)
d.text((mx + ms + 15, my + 3), "메디지오닷컴", font=fb, fill=INK)

fx = mx + ms + 15 + d.textlength("메디지오닷컴", font=fb) + 14
fmn = font("SemiBold", 19)
tw = d.textlength("MEDI-GEO", font=fmn)
d.rounded_rectangle([fx, my + 14, fx + tw + 22, my + 40], radius=13, fill=(224, 242, 254))
d.text((fx + 11, my + 17), "MEDI-GEO", font=fmn, fill=BLUE_DARK)

# --- eyebrow ---------------------------------------------------------
ey = my + ms + 42
fe = font("Bold", 20)
etxt = "병원 전문 AIO · GEO 최적화"
d.rounded_rectangle([X, ey, X + d.textlength(etxt, font=fe) + 40, ey + 40],
                    radius=20, fill=(232, 251, 246), outline=(178, 236, 226), width=2)
d.ellipse([X + 15, ey + 16, X + 23, ey + 24], fill=TEAL)
d.text((X + 31, ey + 8), etxt, font=fe, fill=(13, 122, 114))

# --- headline --------------------------------------------------------
h1 = font("SemiBold", 36)
h2 = font("ExtraBold", 55)
y1 = ey + 78
d.text((X, y1), "환자가 AI에게 묻는 시대,", font=h1, fill=INK_SOFT)
y2 = y1 + 58
d.text((X, y2), "답변의 첫 줄에", font=h2, fill=INK)
y3 = y2 + 72
d.text((X, y3), "우리 병원이 있습니다.", font=h2, fill=(2, 110, 175))
# underline accent under the last line
uw = d.textlength("우리 병원이 있습니다.", font=h2)
d.rounded_rectangle([X + 4, y3 + 74, X + uw * 0.62, y3 + 80], radius=3, fill=(20, 184, 166))

# --- offer pill ------------------------------------------------------
oy = y3 + 112
fof = font("Bold", 25)
o1 = "무료 AI 검색 진단"
o2 = "파일럿 100만 · 월 구독 200만"
w1 = d.textlength(o1, font=fof)
w2 = d.textlength(o2, font=fof)
pill_w = 44 + w1 + 26 + (44 + 26) + w2 + 26
# background card
d.rounded_rectangle([X - 4, oy - 12, X + pill_w + 8, oy + 56], radius=18,
                    fill=(255, 255, 255), outline=(206, 234, 246), width=2)
cx = X + 18
d.text((cx, oy), o1, font=fof, fill=(2, 100, 160))
cx += w1 + 14
d.line([(cx, oy + 6), (cx, oy + 34)], fill=(214, 230, 245), width=2)
cx += 14
d.text((cx, oy), o2, font=fof, fill=TEAL)

# --- bottom line -----------------------------------------------------
fbt = font("Medium", 20)
d.text((X, H - 62), "medi-geo.com  ·  무료 진단 · 파일럿 100만 원 · 월 구독 200만 원 (VAT 별도)",
       font=fbt, fill=MUTED)

img.save(OUT, "JPEG", quality=92, optimize=True, progressive=True)
print(img.size, OUT)
