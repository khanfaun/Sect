# Bản phác công trình (người dùng 2026-11-30): tôi tự dựng hình khối bằng mã, ComfyUI (Qwen 2.1) vẽ lại GIỮ NGUYÊN bố cục.
# Công trình của tu sĩ / tông môn cố ý PHI VẬT LÝ như phim hoạt hình 3D tiên hiệp: tầng tháp tách rời lơ lửng, tháp treo ngược,
# đảo đá bay buộc xích, thác chảy ngược lên trời, vòng phù văn chồng tầng, phi kiếm xếp vòng... Công trình phàm nhân thì bình thường.
#   python tools/phac-ct.py [khoá…]            -> work/canh-dd/phac/<khoá>.png (nền xanh), soat.jpg (bảng xem)
#   (vẽ lại: python tools/canh-dd.py ct <bộ> <khoá…> sẽ dùng phác này làm ảnh 1 nếu có)
import sys, os, math, random
from PIL import Image, ImageDraw
OD = 'work/canh-dd/phac/'; os.makedirs(OD, exist_ok=True)
S = 1024; G = (0, 255, 0); DAT = 900   # mặt đất (chân công trình nằm trên mặt đất)
TUONG, MAI, GO, DA, DA2, NUI = (226, 204, 166), (58, 50, 46), (126, 72, 40), (160, 150, 132), (120, 112, 100), (112, 86, 60)
SANG, LT, VANG, DO, DEN, TRANG = (250, 230, 160), (190, 205, 215), (210, 170, 70), (150, 40, 30), (40, 34, 36), (238, 230, 210)

def mai(d, cx, y, w, h, col=MAI):   # mái cong: đáy rộng, hai đầu hất lên
    t = w * 0.12
    d.polygon([(cx - w / 2 - t, y + h * 0.15), (cx - w / 2, y + h), (cx + w / 2, y + h), (cx + w / 2 + t, y + h * 0.15),
               (cx + w * 0.30, y + h * 0.35), (cx + w * 0.12, y), (cx - w * 0.12, y), (cx - w * 0.30, y + h * 0.35)], fill=col)
def nha(d, cx, day, w, h, mais=1, cot=4, cua=True, tuong=TUONG):   # một tầng nhà: tường, cột, cửa, mái
    top = day - h; d.rectangle((cx - w / 2, top, cx + w / 2, day), fill=tuong)
    for i in range(cot): x = cx - w / 2 + (i + 0.5) * w / cot; d.rectangle((x - w * 0.02, top, x + w * 0.02, day), fill=GO)
    if cua: d.rectangle((cx - w * 0.11, day - h * 0.62, cx + w * 0.11, day), fill=GO)
    mh = h * 0.55
    for k in range(mais): mai(d, cx, top - mh * (k + 1) + mh * 0.35 * k, w * (1.15 - 0.22 * k), mh)
    return top - mh * mais
def thap(d, cx, day, w, tang, gian=0, lech=0, nguoc=False):   # tháp nhiều tầng; gian>0: các tầng tách rời lơ lửng; nguoc: treo ngược
    y = day; out = []
    for i in range(tang):
        ww = w * (1 - 0.1 * i); hh = ww * 0.42; x = cx + lech * i
        if nguoc: d.rectangle((x - ww / 2, y, x + ww / 2, y + hh), fill=TUONG); mai(d, x, y + hh, ww * 1.15, -hh * 0.5) if False else d.polygon([(x - ww * 0.65, y + hh), (x + ww * 0.65, y + hh), (x + ww * 0.12, y + hh * 1.5), (x - ww * 0.12, y + hh * 1.5)], fill=MAI); y += hh * 1.5 + gian
        else: t = nha(d, x, y, ww, hh, 1, 3, i == 0); out.append((x, t)); y = t - gian
    return y
def dao(d, cx, top, w, sau=None):   # đảo đá lơ lửng: mặt phẳng trên, chóp đá lởm chởm bên dưới
    sau = sau or w * 0.55; rnd = random.Random(int(cx + top)); pts = [(cx - w / 2, top), (cx + w / 2, top)]
    n = 7
    for i in range(n + 1):
        f = i / n; x = cx + w / 2 - f * w; dy = sau * math.sin(math.pi * f) * (0.75 + 0.25 * rnd.random())
        pts.append((x, top + 10 + dy))
    d.polygon(pts, fill=NUI); d.rectangle((cx - w / 2, top - 8, cx + w / 2, top + 6), fill=DA2)
    for i in range(4): x = cx - w * 0.3 + i * w * 0.2; d.line([(x, top + 20), (x + rnd.randint(-12, 12), top + sau * 0.8)], fill=(90, 66, 46), width=4)   # rễ treo
def vong(d, cx, cy, rx, ry, col=SANG, w=8): d.ellipse((cx - rx, cy - ry, cx + rx, cy + ry), outline=col, width=w)
def tinh(d, cx, cy, s, col=LT): d.polygon([(cx, cy - s), (cx + s * 0.55, cy - s * 0.2), (cx + s * 0.4, cy + s * 0.7), (cx, cy + s), (cx - s * 0.4, cy + s * 0.7), (cx - s * 0.55, cy - s * 0.2)], fill=col)
def xich(d, a, b, n=14):
    for i in range(n + 1): f = i / n; x = a[0] + (b[0] - a[0]) * f; y = a[1] + (b[1] - a[1]) * f + math.sin(math.pi * f) * 18; d.ellipse((x - 5, y - 5, x + 5, y + 5), outline=DA2, width=3)
def kiem(d, x, y, dai, goc):   # phi kiếm
    a = math.radians(goc); dx, dy = math.cos(a) * dai, math.sin(a) * dai; px, py = -math.sin(a) * 7, math.cos(a) * 7
    d.polygon([(x + px, y + py), (x + dx, y + dy), (x - px, y - py)], fill=(200, 205, 210)); d.line([(x - px * 2.5, y - py * 2.5), (x + px * 2.5, y + py * 2.5)], fill=VANG, width=6)
def lo_dan(d, cx, cy, s):   # lò đan ba chân
    d.ellipse((cx - s, cy - s * 0.8, cx + s, cy + s * 0.8), fill=(150, 110, 60)); d.rectangle((cx - s * 0.75, cy - s * 1.0, cx + s * 0.75, cy - s * 0.75), fill=(120, 86, 46))
    for k in (-0.6, 0, 0.6): d.line([(cx + s * k, cy + s * 0.6), (cx + s * k * 1.2, cy + s * 1.3)], fill=(100, 70, 40), width=14)
    for k in (-1.08, 1.08): d.ellipse((cx + s * k - 18, cy - s * 0.5, cx + s * k + 18, cy - s * 0.1), outline=(120, 86, 46), width=8)
def khoi(d, x, y, cao, col=(200, 190, 175)):
    pts = [(x + math.sin(t / 8) * 22, y - t) for t in range(0, int(cao), 6)]; d.line(pts, fill=col, width=18)
def co(d, x, day, cao, col=DO, dai=60):   # cột cờ / phướn
    d.line([(x, day), (x, day - cao)], fill=GO, width=8); d.polygon([(x, day - cao), (x + dai, day - cao + 15), (x + dai * 0.9, day - cao + 90), (x, day - cao + 80)], fill=col)
def long_den(d, x, y, col=DO): d.ellipse((x - 14, y - 18, x + 14, y + 18), fill=col); d.line([(x, y - 30), (x, y - 18)], fill=DEN, width=3)
def phu(d, x, y, cao=70):   # dây phù vàng
    d.rectangle((x - 9, y, x + 9, y + cao), fill=VANG); d.line([(x, y + 10), (x, y + cao - 10)], fill=DO, width=3)
def bai_lau(d, cx, day, w, h):   # cổng bài lâu ba gian
    for k in (-0.5, -0.17, 0.17, 0.5): d.rectangle((cx + w * k - 14, day - h, cx + w * k + 14, day), fill=DA)
    mai(d, cx, day - h - 70, w * 0.5, 80); mai(d, cx - w * 0.33, day - h * 0.75 - 50, w * 0.33, 60); mai(d, cx + w * 0.33, day - h * 0.75 - 50, w * 0.33, 60)
    d.rectangle((cx - w * 0.14, day - h + 10, cx + w * 0.14, day - h + 70), fill=VANG)
def may(d, cx, cy, w):   # mây cuộn (nét)
    for i in range(4): x = cx - w / 2 + i * w / 4 + w / 8; d.ellipse((x - w / 7, cy - w / 12, x + w / 7, cy + w / 12), fill=TRANG, outline=DA2, width=4)
def nen(d, cx, day, w, h=30, col=DA): d.rectangle((cx - w / 2, day - h, cx + w / 2, day), fill=col)   # bệ đá thấp (một phần công trình, không phải đế)

DONG, KEM, NAU, NUOC = (176, 132, 62), (222, 196, 150), (84, 60, 42), (196, 174, 140)
def vong_dac(d, cx, cy, rx, ry, day=20, col=DONG):   # vòng đặc bản rộng, viền mực hai mép
    d.ellipse((cx - rx, cy - ry, cx + rx, cy + ry), outline=col, width=day)
    d.ellipse((cx - rx, cy - ry, cx + rx, cy + ry), outline=DEN, width=3)
    d.ellipse((cx - rx + day, cy - ry + day, cx + rx - day, cy + ry - day), outline=DEN, width=3)
def may_dac(d, cx, cy, w):   # cụm mây đặc màu kem
    for dx, r in ((-.36, .13), (-.14, .2), (.12, .18), (.35, .13)): d.ellipse((cx + dx * w - r * w, cy - r * w, cx + dx * w + r * w, cy + r * w * .5), fill=KEM)
    d.rounded_rectangle((cx - w * .5, cy - w * .02, cx + w * .5, cy + w * .1), int(w * .06), fill=KEM)
def lua(d, x, day, r, cao, col=(222, 128, 48)): d.polygon([(x - r, day), (x - r * 1.1, day - cao * .4), (x - r * .4, day - cao * .55), (x, day - cao), (x + r * .5, day - cao * .5), (x + r * 1.1, day - cao * .35), (x + r, day)], fill=col)
def nguoi(d, x, day, cao=90, col=(120, 84, 56)):
    r = cao * .12; d.ellipse((x - r, day - cao, x + r, day - cao + 2 * r), fill=(206, 168, 122)); d.polygon([(x - r * .9, day - cao + 2 * r), (x + r * .9, day - cao + 2 * r), (x + r * 2, day), (x - r * 2, day)], fill=col)
def thien(d, x, day, s=40, col=(170, 120, 62)):   # người ngồi thiền
    d.polygon([(x - s, day), (x + s, day), (x + s * .4, day - s * 1.1), (x - s * .4, day - s * 1.1)], fill=col); d.ellipse((x - s * .3, day - s * 1.7, x + s * .3, day - s * 1.05), fill=(206, 168, 122))
def ngua(d, x, day, s=1.0, col=NAU):
    d.ellipse((x - 60 * s, day - 110 * s, x + 50 * s, day - 60 * s), fill=col); d.polygon([(x + 25 * s, day - 100 * s), (x + 55 * s, day - 165 * s), (x + 95 * s, day - 140 * s), (x + 60 * s, day - 120 * s), (x + 50 * s, day - 75 * s)], fill=col)
    for dx in (-48, -30, 22, 38): d.rectangle((x + (dx - 5) * s, day - 75 * s, x + (dx + 5) * s, day), fill=col)
def kiem_dung(d, cx, mui, dai, w, xuong=True, col=(186, 150, 92)):   # kiếm Trung Hoa (jian) đứng; mui = y mũi kiếm; chắn tay ngắn, KHÔNG làm chữ thập dài (ra kiếm châu Âu)
    h = -1 if xuong else 1; y = lambda t: mui + h * t * dai; w2 = w * .8
    d.polygon([(cx, y(0)), (cx - w2 / 2, y(.07)), (cx - w2 / 2, y(.78)), (cx + w2 / 2, y(.78)), (cx + w2 / 2, y(.07))], fill=col)
    d.line([(cx, y(.03)), (cx, y(.77))], fill=NAU, width=4)
    d.polygon([(cx - w * .85, y(.755)), (cx - w * .6, y(.80)), (cx + w * .6, y(.80)), (cx + w * .85, y(.755)), (cx + w * .3, y(.775)), (cx - w * .3, y(.775))], fill=DONG)
    a, b = sorted((y(.80), y(.94))); d.rectangle((cx - w * .2, a, cx + w * .2, b), fill=GO)
    a, b = sorted((y(.94), y(.975))); d.rounded_rectangle((cx - w * .34, a, cx + w * .34, b), 4, fill=DONG)
    d.line([(cx + w * .3, y(.957)), (cx + w * .75, y(.93)), (cx + w * .75, y(.90))], fill=DO, width=4); d.polygon([(cx + w * .75, y(.90)), (cx + w * .55, y(.82)), (cx + w * .95, y(.82))], fill=DO)
def da(d, pts, col=NUI): d.polygon(pts, fill=col)
def so_lau(d, cx, cy, r):   # sọ thú có sừng
    d.polygon([(cx - r * .6, cy - r * .3), (cx - r * 1.9, cy - r * 1.2), (cx - r * 1.2, cy + r * .1)], fill=DA); d.polygon([(cx + r * .6, cy - r * .3), (cx + r * 1.9, cy - r * 1.2), (cx + r * 1.2, cy + r * .1)], fill=DA)
    d.polygon([(cx - r, cy - r * .6), (cx + r, cy - r * .6), (cx + r * .8, cy + r * .3), (cx + r * .4, cy + r), (cx - r * .4, cy + r), (cx - r * .8, cy + r * .3)], fill=KEM)
    for k in (-.45, .45): d.ellipse((cx + r * k - r * .2, cy - r * .25, cx + r * k + r * .2, cy + r * .15), fill=DEN)
def gian_sach(d, x, day, w=90): d.rectangle((x - w / 2, day - 80, x + w / 2, day), outline=GO, width=8)

def ve(k):
    im = Image.new('RGB', (S, S), G); d = ImageDraw.Draw(im); c = S / 2
    # ---------------- phàm nhân ----------------
    if k == 'inn':
        y = nha(d, c, DAT, 360, 130, 1, 4); y = nha(d, c, y + 50, 330, 120, 1, 4, False); nha(d, c, y + 50, 300, 110, 1, 4, False)
        for i in range(5): long_den(d, c - 160 + i * 80, DAT - 150)
        d.rectangle((c + 200, DAT - 330, c + 236, DAT - 40), fill=(220, 210, 190))
    elif k == 'tea':
        d.rectangle((c - 280, DAT - 150, c + 280, DAT), fill=(200, 180, 140)); mai(d, c, DAT - 260, 640, 120)
        for i in range(6): x = c - 250 + i * 100; d.rectangle((x - 10, DAT - 150, x + 10, DAT), fill=GO)
        for i in range(3): x = c - 160 + i * 160; d.rectangle((x - 40, DAT - 70, x + 40, DAT - 55), fill=GO); d.ellipse((x - 14, DAT - 92, x + 14, DAT - 70), fill=DA2)
        co(d, c + 300, DAT, 330, (220, 210, 190))
    elif k == 'tuu':
        nha(d, c - 40, DAT, 320, 140, 1, 3); co(d, c + 220, DAT, 460, DO, 50)
        for r in range(3):
            for i in range(4 - r): d.ellipse((c - 330 + i * 52 + r * 26, DAT - 50 - r * 46, c - 282 + i * 52 + r * 26, DAT - r * 46), fill=(150, 100, 60))
    elif k == 'board':
        d.rectangle((c - 340, DAT - 300, c + 340, DAT - 40), fill=GO); mai(d, c, DAT - 400, 760, 110)
        rnd = random.Random(3)
        for i in range(22): x = c - 320 + rnd.random() * 600; y = DAT - 290 + rnd.random() * 200; d.rectangle((x, y, x + 50, y + 66), fill=(232, 220, 196))
        for x in (c - 370, c + 370): d.line([(x, DAT), (x, DAT - 260)], fill=GO, width=10); long_den(d, x, DAT - 280)
        d.rectangle((c - 350, DAT - 40, c - 330, DAT), fill=GO); d.rectangle((c + 330, DAT - 40, c + 350, DAT), fill=GO)
    # ---------------- tu sĩ: phi vật lý ----------------
    elif k == 'shop':   # lầu chợ thấp, rộng, cổng tròn; HỒ LÔ báu khổng lồ lơ lửng ngay trên nóc, đế mây đặc; bốn hộp báu hai bên
        y = nha(d, c, DAT, 560, 180, 1, 4, False); d.ellipse((c - 75, DAT - 150, c + 75, DAT), fill=GO)
        for i in range(6): phu(d, c - 245 + i * 98, DAT - 176, 62)
        gy = y - 150; may_dac(d, c, gy + 125, 300); d.ellipse((c - 84, gy - 30, c + 84, gy + 120), fill=VANG); d.ellipse((c - 54, gy - 120, c + 54, gy - 10), fill=VANG); d.rectangle((c - 14, gy - 152, c + 14, gy - 112), fill=GO); d.rectangle((c - 50, gy - 32, c + 50, gy - 12), fill=DO)
        for x, yy in ((-250, 20), (-190, -90), (190, -90), (250, 20)): d.rectangle((c + x - 36, gy + yy - 26, c + x + 36, gy + yy + 26), fill=GO, outline=VANG, width=7)
    elif k == 'doilt':   # tháp đá tròn hai tầng; linh thạch khổng lồ màu hổ phách (khối đặc, nhiều mặt) lơ lửng trên nóc, vòng đồng đặc quanh nó
        y = nha(d, c, DAT, 420, 170, 1, 4); y = nha(d, c, y + 30, 300, 120, 1, 3, False)
        cy = y - 190; tinh(d, c, cy, 170, (214, 160, 78)); d.polygon([(c, cy - 170), (c + 94, cy - 34), (c, cy + 20)], fill=(234, 192, 112)); d.polygon([(c, cy - 170), (c - 94, cy - 34), (c, cy + 20)], fill=(188, 132, 60))
        d.arc((c - 230, cy - 45, c + 230, cy + 75), -20, 200, fill=DONG, width=22)
        for x in (c - 300, c + 300): d.rectangle((x - 60, DAT - 55, x + 60, DAT), fill=GO); [tinh(d, x + dx, DAT - 85, 36, (214, 160, 78)) for dx in (-34, 0, 34)]
    elif k == 'truyen':   # bệ tròn thấp, tám cột gắn linh thạch hổ phách; HỒN THIÊN NGHI ba vòng đồng đặc lồng nhau lơ lửng, lõi xoáy hổ phách ở giữa
        d.polygon([(c - 380, DAT), (c + 380, DAT), (c + 340, DAT - 50), (c - 340, DAT - 50)], fill=(176, 144, 102)); d.polygon([(c - 300, DAT - 50), (c + 300, DAT - 50), (c + 270, DAT - 84), (c - 270, DAT - 84)], fill=(204, 170, 122))
        for x, h in ((-345, 130), (-250, 170), (-160, 210), (160, 210), (250, 170), (345, 130)): d.rectangle((c + x - 18, DAT - 50 - h, c + x + 18, DAT - 40), fill=(150, 118, 80)); tinh(d, c + x, DAT - 90 - h, 34, (214, 160, 78))
        cy = 420; vong_dac(d, c, cy, 290, 290, 34); vong_dac(d, c, cy, 235, 95, 24, (150, 110, 56)); vong_dac(d, c, cy, 95, 235, 24, (196, 150, 78))
        d.ellipse((c - 84, cy - 84, c + 84, cy + 84), fill=(226, 172, 90)); d.arc((c - 54, cy - 54, c + 54, cy + 54), 0, 250, fill=NAU, width=7); d.arc((c - 26, cy - 26, c + 26, cy + 26), 120, 380, fill=NAU, width=7)
    # ---------------- tông môn: phi vật lý ----------------
    elif k == 'nghisu':   # đại điện THẤP và RỘNG (chỗ đặt sát dải NPC, nền đã là đảo bay nên KHÔNG vẽ đảo lớn bên dưới); hai lầu nhỏ trên đảo con bay hai bên, nối xích vào mái
        nha(d, c, DAT, 520, 150, 2, 6); d.rectangle((c - 40, DAT - 12, c + 40, DAT), fill=DO)
        for k_ in (-1, 1): dao(d, c + k_ * 405, 720, 150, 90); thap(d, c + k_ * 405, 712, 92, 1); xich(d, (c + k_ * 375, 760), (c + k_ * 285, 800), 7)
    elif k == 'tangkinh':   # tháp sáu tầng: hai tầng dưới đứng trên đất, bốn tầng trên tách rời lơ lửng lệch nhau; sách mở và ngọc giản lớn bay hai bên
        y = DAT
        for i, (w, h, dx, gap) in enumerate(((290, 100, 0, 0), (250, 84, 0, -8), (220, 70, -34, 34), (190, 62, 34, 30), (160, 54, -26, 28), (130, 46, 0, 26))):
            y -= gap; x = c + dx
            if gap > 0: d.polygon([(x - w * .52, y - 10), (x + w * .52, y - 10), (x + w * .3, y + 6), (x - w * .3, y + 6)], fill=NUI)
            y = nha(d, x, y - (10 if gap > 0 else 0), w, h, 1, 3, i == 0)
        for k_ in (-1, 1):
            for j, (xx, yy) in enumerate(((250, 250), (330, 400), (260, 540))):
                x = c + k_ * xx
                if j == 1: d.rounded_rectangle((x - 22, yy - 60, x + 22, yy + 60), 8, fill=DONG, outline=NAU, width=5)
                else: d.polygon([(x, yy + 8), (x - 66, yy - 14), (x - 66, yy - 62), (x, yy - 40), (x + 66, yy - 62), (x + 66, yy - 14)], fill=KEM, outline=NAU); d.line([(x, yy - 40), (x, yy + 8)], fill=NAU, width=6)
    elif k == 'danphong':   # đan phòng xây hình LÒ ĐAN khổng lồ: thân lò ba chân là toà nhà (cửa tròn giữa bụng lò), mái cong là nắp lò, lửa dưới đáy, mây đan đặc bốc trên nóc
        for x in (c - 210, c, c + 210): d.polygon([(x - 34, DAT - 190), (x + 34, DAT - 190), (x + 22, DAT), (x - 22, DAT)], fill=(120, 86, 46))
        for x in (c - 110, c + 110): lua(d, x, DAT, 50, 150)
        d.ellipse((c - 300, DAT - 560, c + 300, DAT - 120), fill=(158, 116, 62)); d.rectangle((c - 250, DAT - 560, c + 250, DAT - 500), fill=(120, 86, 46))
        for x in (c - 330, c + 330): d.ellipse((x - 44, DAT - 450, x + 44, DAT - 290), outline=(120, 86, 46), width=20)
        d.ellipse((c - 85, DAT - 400, c + 85, DAT - 230), fill=GO)
        for x in (c - 180, c + 180): d.ellipse((x - 34, DAT - 360, x + 34, DAT - 292), fill=SANG)
        mai(d, c, DAT - 660, 560, 110); mai(d, c, DAT - 735, 340, 90); may_dac(d, c, DAT - 790, 210)
        for x, y in ((c - 400, 330), (c - 360, 200), (c + 360, 200), (c + 400, 330)): d.ellipse((x - 26, y - 26, x + 26, y + 26), fill=DONG, outline=NAU, width=4)
    elif k == 'luyenhon':   # tháp đen liền khối; sau lưng một VÒNG ĐỒNG ĐẶC lớn treo 9 lá cờ hồn to, sát nhau; lửa hồn đặc hai bên chân
        cy = 450; vong_dac(d, c, cy, 340, 340, 34, (104, 78, 60))
        for i in range(9):
            a = math.radians(180 + i * 22.5); x = c + math.cos(a) * 340; yy = cy + math.sin(a) * 340
            d.polygon([(x - 44, yy - 10), (x + 44, yy - 10), (x + 44, yy + 130), (x, yy + 165), (x - 44, yy + 130)], fill=(92, 56, 66)); d.rectangle((x - 54, yy - 22, x + 54, yy - 6), fill=DONG); d.polygon([(x, yy + 12), (x + 24, yy + 62), (x, yy + 112), (x - 24, yy + 62)], outline=VANG, width=8); d.rectangle((x - 5, yy + 40, x + 5, yy + 84), fill=VANG)   # KHÔNG vẽ chấm đỏ trên nền kem (giống quốc kỳ)
        y = DAT
        for i in range(4): ww = 330 - 48 * i; y = nha(d, c, y, ww, ww * 0.42, 1, 3, i == 0, (72, 60, 62)) + 12
        for x in (c - 300, c - 235, c + 235, c + 300): lua(d, x, DAT, 28, 120, (126, 60, 84))
    # ---------------- phàm nhân (thêm) ----------------
    elif k == 'taphoa':   # quán thấp, mặt trước là quầy mở; nón, giỏ, hồ lô treo dưới hiên; bao gạo, chum hai bên
        d.rectangle((c - 270, DAT - 250, c + 270, DAT), fill=TUONG); d.rectangle((c - 230, DAT - 220, c + 230, DAT - 90), fill=NAU); d.rectangle((c - 280, DAT - 95, c + 280, DAT), fill=GO); mai(d, c, DAT - 370, 600, 130)
        for i, ch in enumerate('ognogno'):
            x = c - 210 + i * 70; d.line([(x, DAT - 245), (x, DAT - 190)], fill=DEN, width=3)
            if ch == 'o': d.polygon([(x - 34, DAT - 160), (x + 34, DAT - 160), (x, DAT - 198)], fill=VANG)
            elif ch == 'g': d.ellipse((x - 14, DAT - 200, x + 14, DAT - 174), fill=(196, 140, 70)); d.ellipse((x - 20, DAT - 180, x + 20, DAT - 140), fill=(196, 140, 70))
            else: d.rectangle((x - 22, DAT - 190, x + 22, DAT - 146), fill=DO)
        for i in range(6): d.ellipse((c - 220 + i * 75, DAT - 122, c - 160 + i * 75, DAT - 88), fill=[VANG, DO, KEM][i % 3])
        for x in (c - 350, c + 350): d.ellipse((x - 46, DAT - 110, x + 46, DAT), fill=KEM); d.ellipse((x - 30, DAT - 165, x + 34, DAT - 90), fill=(200, 170, 120))
    elif k == 'laibuon':   # hai lều vải sọc, xe bò chất hàng ở giữa, hòm và cuộn lụa, cờ buôn
        for cx, w in ((c - 240, 380), (c + 260, 340)):
            for i in range(6):
                x0, x1 = cx - w / 2 + i * w / 6, cx - w / 2 + (i + 1) * w / 6; d.polygon([(cx, DAT - 420), (x0, DAT - 190), (x1, DAT - 190)], fill=DO if i % 2 else KEM)
            d.rectangle((cx - w * .45, DAT - 190, cx + w * .45, DAT), fill=(190, 150, 100)); d.polygon([(cx - 60, DAT), (cx + 60, DAT), (cx, DAT - 185)], fill=NAU); d.rectangle((cx - 4, DAT - 530, cx + 4, DAT - 415), fill=GO); d.polygon([(cx + 4, DAT - 528), (cx + 84, DAT - 498), (cx + 4, DAT - 468)], fill=VANG)
        d.rectangle((c - 90, DAT - 110, c + 130, DAT - 70), fill=GO)
        for i in range(3): d.rectangle((c - 80 + i * 68, DAT - 180, c - 20 + i * 68, DAT - 110), fill=[GO, VANG, (150, 100, 60)][i], outline=DEN, width=3)
        for i in range(2): d.rounded_rectangle((c - 50 + i * 70, DAT - 225, c + 14 + i * 70, DAT - 182), 20, fill=[DO, VANG][i])
        for x in (c - 40, c + 85): d.ellipse((x - 48, DAT - 96, x + 48, DAT), outline=NAU, width=12); d.line([(x - 40, DAT - 48), (x + 40, DAT - 48)], fill=NAU, width=8)
    elif k == 'tram':   # chuồng ngựa dài thấp 4 gian mở, ngựa thò ra, cỏ khô; cột cờ hiệu cao và trống
        d.rectangle((c - 380, DAT - 210, c + 250, DAT), fill=NAU); mai(d, c - 65, DAT - 320, 680, 120)
        for i in range(5): x = c - 380 + i * 157; d.rectangle((x - 10, DAT - 215, x + 10, DAT), fill=GO)
        for i in (0, 1, 3): ngua(d, c - 305 + i * 157, DAT, .85, (150, 100, 60))
        d.ellipse((c - 50, DAT - 90, c + 70, DAT + 20), fill=VANG); d.rectangle((c - 60, DAT, c + 80, DAT + 24), fill=G)
        d.rectangle((c - 380, DAT - 62, c + 250, DAT - 48), fill=GO)
        d.rectangle((c + 340, 180, c + 356, DAT), fill=GO); d.polygon([(c + 356, 190), (c + 480, 235), (c + 356, 285)], fill=DO)
        d.rectangle((c + 300, DAT - 60, c + 400, DAT - 46), fill=GO); d.ellipse((c + 305, DAT - 150, c + 395, DAT - 60), fill=DO, outline=VANG, width=10)
    elif k == 'camdo':   # tiệm gạch hẹp và cao, tường đầu hồi bậc thang; ô cửa quầy cao có song; biển dọc lớn; đồ cầm bày hai bên
        d.rectangle((c - 190, DAT - 560, c + 190, DAT), fill=(168, 124, 82))
        for i, w in enumerate((210, 150, 90)): d.rectangle((c - w, DAT - 590 - i * 42, c + w, DAT - 545 - i * 42), fill=MAI)
        d.rectangle((c - 120, DAT - 250, c + 120, DAT - 130), fill=NAU)
        for i in range(7): d.rectangle((c - 108 + i * 34, DAT - 250, c - 98 + i * 34, DAT - 130), fill=VANG)
        d.rectangle((c - 140, DAT - 130, c + 140, DAT - 110), fill=GO); d.polygon([(c, DAT - 520), (c + 110, DAT - 410), (c, DAT - 300), (c - 110, DAT - 410)], fill=DEN, outline=VANG, width=12); d.rectangle((c - 26, DAT - 436, c + 26, DAT - 384), fill=VANG)
        d.rectangle((c + 210, DAT - 480, c + 280, DAT - 150), fill=GO, outline=VANG, width=8); d.line([(c + 180, DAT - 490), (c + 300, DAT - 490)], fill=NAU, width=12)
        d.rectangle((c - 330, DAT - 70, c - 210, DAT), fill=GO); d.ellipse((c - 310, DAT - 150, c - 250, DAT - 68), fill=DONG); kiem_dung(d, c - 228, DAT - 70, 170, 14)
    elif k == 'vay':   # tiền trang: khối đá vuông thấp như két, cửa sắt đinh tán, ĐỒNG TIỀN lỗ vuông khổng lồ trên cửa, hai rương
        d.polygon([(c - 340, DAT), (c + 340, DAT), (c + 300, DAT - 420), (c - 300, DAT - 420)], fill=(176, 146, 106)); d.rectangle((c - 330, DAT - 450, c + 330, DAT - 410), fill=NAU); mai(d, c, DAT - 540, 560, 100)
        d.ellipse((c - 110, DAT - 420, c + 110, DAT - 200), fill=VANG, outline=NAU, width=8); d.rectangle((c - 32, DAT - 342, c + 32, DAT - 278), fill=NAU)
        d.rectangle((c - 100, DAT - 190, c + 100, DAT), fill=(70, 58, 52)); d.line([(c, DAT - 190), (c, DAT)], fill=VANG, width=6)
        for i in range(3):
            for x in (-75, -40, 40, 75): d.ellipse((c + x - 8, DAT - 165 + i * 55, c + x + 8, DAT - 149 + i * 55), fill=VANG)
        for x in (c - 240, c + 240): d.rounded_rectangle((x - 65, DAT - 90, x + 65, DAT), 12, fill=GO, outline=VANG, width=8)
    elif k == 'quanphu':   # nha môn: cổng công đường mái kép giữa hai bức tường, hai trống lớn trên giá, sư tử đá, hoành phi
        d.rectangle((c - 440, DAT - 170, c + 440, DAT), fill=(186, 120, 82)); d.rectangle((c - 450, DAT - 200, c + 450, DAT - 168), fill=MAI)
        nha(d, c, DAT, 420, 230, 2, 4); d.rectangle((c - 85, DAT - 220, c + 85, DAT - 165), fill=DEN, outline=VANG, width=6)
        for x in (c - 345, c + 345):
            for dx in (-45, 45): d.line([(x, DAT - 130), (x + dx, DAT)], fill=GO, width=12)
            d.ellipse((x - 70, DAT - 240, x + 70, DAT - 100), fill=DO, outline=VANG, width=12); d.ellipse((x - 44, DAT - 214, x + 44, DAT - 126), fill=KEM)
        for x in (c - 225, c + 225): d.rectangle((x - 30, DAT - 45, x + 30, DAT), fill=DA2); d.ellipse((x - 28, DAT - 125, x + 28, DAT - 40), fill=DA); d.ellipse((x - 26, DAT - 155, x + 26, DAT - 103), fill=DA)
    # ---------------- tu sĩ (thêm): phi vật lý ----------------
    elif k == 'ghost':   # quỷ thị: hai cây khô uốn thành cổng vòm, trăng KHUYẾT vàng treo giữa vòm, đèn lồng; ba THUYỀN quán lớn bay lơ lửng trong cổng (trong cổng chỉ có thuyền)
        d.ellipse((c - 80, 270, c + 80, 430), fill=VANG); d.ellipse((c - 40, 250, c + 110, 400), fill=G)
        for k_ in (-1, 1):
            d.polygon([(c + k_ * 430, DAT), (c + k_ * 320, DAT), (c + k_ * 350, 560), (c + k_ * 270, 330), (c - k_ * 14, 170), (c - k_ * 14, 110), (c + k_ * 310, 250), (c + k_ * 420, 520)], fill=NAU)
            for P in (((400, 500), (405, 440), (495, 340)), ((330, 320), (290, 260), (430, 130)), ((170, 200), (130, 170), (200, 60)), ((60, 150), (20, 135), (50, 50))): d.polygon([(c + k_ * x, y) for x, y in P], fill=NAU)
            for x, y0, y in ((225, 290, 350), (120, 225, 270)): d.line([(c + k_ * x, y0), (c + k_ * x, y)], fill=DEN, width=5); d.ellipse((c + k_ * x - 24, y, c + k_ * x + 24, y + 62), fill=VANG)
        for x, y, sc in ((c - 135, 590, 1.1), (c + 150, 690, 1.1), (c - 60, 850, 1.45)):
            d.polygon([(x - 130 * sc, y - 40 * sc), (x + 130 * sc, y - 40 * sc), (x + 85 * sc, y + 22 * sc), (x - 85 * sc, y + 22 * sc)], fill=(74, 54, 46)); d.rectangle((x - 70 * sc, y - 90 * sc, x + 70 * sc, y - 36 * sc), fill=(170, 124, 80)); mai(d, x, y - 138 * sc, 160 * sc, 54 * sc, (92, 56, 66)); long_den(d, x - 92 * sc, y - 60 * sc)
    elif k == 'amhoi':   # ám hội: MẶT NẠ ĐÁ khổng lồ, miệng mặt nạ là cửa; trán mặt nạ nứt rời thành mảng lơ lửng, buộc xích; hai tượng vệ
        da(d, [(c - 340, DAT), (c + 340, DAT), (c + 320, 470), (c + 260, 400), (c - 260, 400), (c - 320, 470)], (92, 72, 60))
        da(d, [(c - 290, 350), (c + 290, 350), (c + 240, 190), (c, 110), (c - 240, 190)], (92, 72, 60)); d.polygon([(c - 60, 330), (c + 60, 330), (c, 170)], fill=VANG)
        for x in (-230, -80, 80, 230): xich(d, (c + x, 345), (c + x, 405), 4)
        for k_ in (-1, 1):
            d.polygon([(c + k_ * 60, 540), (c + k_ * 240, 480), (c + k_ * 230, 550), (c + k_ * 90, 575)], fill=VANG); d.polygon([(c + k_ * 320, 430), (c + k_ * 440, 300), (c + k_ * 340, 560)], fill=NAU)
            d.rectangle((c + k_ * 410 - 40, DAT - 50, c + k_ * 410 + 40, DAT), fill=DA2); nguoi(d, c + k_ * 410, DAT - 50, 220, DA2); d.line([(c + k_ * 460, DAT), (c + k_ * 460, DAT - 330)], fill=GO, width=10)
        d.polygon([(c, 520), (c - 45, 640), (c + 45, 640)], fill=(120, 92, 72)); d.rounded_rectangle((c - 190, 680, c + 190, DAT + 30), 60, fill=DEN); d.rectangle((c - 200, DAT, c + 200, DAT + 40), fill=G)
        for i in range(4): x = c - 140 + i * 94; d.polygon([(x - 24, 682), (x + 24, 682), (x, 735)], fill=KEM)
        d.rectangle((c - 80, 760, c + 80, DAT), fill=DO); d.line([(c, 760), (c, DAT)], fill=VANG, width=6)
    elif k == 'loidai':   # lôi đài: sàn đấu vuông cao đặt trên đất, bậc thang giữa, bốn cột xích, chiêng giữa; HAI THANH KIẾM khổng lồ (thấy rõ chuôi) bắt chéo lơ lửng phía trên
        for goc, x in ((32, c + 80), (-32, c - 80)):
            lop = Image.new('RGBA', (S, S), (0, 0, 0, 0)); kiem_dung(ImageDraw.Draw(lop), S // 2, 820, 660, 60); lop = lop.rotate(-goc, center=(S // 2, 470)); im.paste(lop, (int(x - c), -120), lop)
        d.polygon([(c - 430, DAT), (c + 430, DAT), (c + 400, DAT - 130), (c - 400, DAT - 130)], fill=(196, 160, 112)); d.rectangle((c - 430, DAT - 160, c + 430, DAT - 126), fill=NAU)
        for i in range(5): d.rectangle((c - 90 + i * 4, DAT - 26 * (i + 1), c + 90 - i * 4, DAT - 26 * i - 4), fill=DO)
        y = DAT - 160
        for x in (-400, -220, 220, 400): d.rectangle((c + x - 16, y - 190, c + x + 16, y), fill=GO); d.ellipse((c + x - 24, y - 226, c + x + 24, y - 178), fill=DONG)
        for x0, x1 in ((-400, -220), (220, 400)): xich(d, (c + x0, y - 140), (c + x1, y - 140)); xich(d, (c + x0, y - 70), (c + x1, y - 70))
        for x in (-110, 96): d.rectangle((c + x, y - 200, c + x + 14, y), fill=DO)
        d.rectangle((c - 125, y - 212, c + 125, y - 194), fill=DO); d.ellipse((c - 74, y - 178, c + 74, y - 30), fill=VANG, outline=NAU, width=8)
    elif k == 'thuongcac':   # treo thưởng các: tháp thanh bốn tầng treo thẻ; hai CUỘN TRANH khổng lồ mở dọc lơ lửng hai bên vẽ đầu yêu thú
        thap(d, c, DAT, 270, 4)
        for r, (y, n, w) in enumerate(((DAT - 100, 4, 220), (DAT - 265, 4, 190), (DAT - 415, 3, 140))):
            for i in range(n): x = c - w / 2 + i * w / (n - 1); d.rectangle((x - 13, y, x + 13, y + 46), fill=VANG, outline=NAU, width=3)
        for k_ in (-1, 1):
            x = c + k_ * 330; d.rectangle((x - 95, 330, x + 95, 780), fill=KEM)
            for y in (320, 780): d.rounded_rectangle((x - 120, y - 16, x + 120, y + 16), 14, fill=GO); d.ellipse((x - 136, y - 18, x - 104, y + 18), fill=DONG); d.ellipse((x + 104, y - 18, x + 136, y + 18), fill=DONG)
            d.ellipse((x - 56, 450, x + 56, 570), fill=(130, 70, 50)); d.polygon([(x - 54, 490), (x - 80, 390), (x - 12, 455)], fill=(130, 70, 50)); d.polygon([(x + 54, 490), (x + 80, 390), (x + 12, 455)], fill=(130, 70, 50))
            for e in (-22, 22): d.ellipse((x + e - 9, 490, x + e + 9, 508), fill=VANG)
            for i in range(3): d.rectangle((x - 60, 630 + i * 40, x + 60, 642 + i * 40), fill=NAU)
    # ---------------- tông môn (thêm): phi vật lý ----------------
    elif k == 'sonmon':   # sơn môn: hai THANH KIẾM khổng lồ cắm xuống làm trụ; mái cổng và biển lơ lửng giữa hai chuôi; bậc thềm đá rời bay lên qua cổng
        for k_ in (-1, 1): kiem_dung(d, c + k_ * 300, DAT, 800, 90); da(d, [(c + k_ * 300 - 110, DAT), (c + k_ * 300 - 70, DAT - 90), (c + k_ * 300 + 60, DAT - 110), (c + k_ * 300 + 110, DAT)])
        mai(d, c, 130, 340, 110); mai(d, c, 215, 290, 80); d.rectangle((c - 130, 295, c + 130, 385), fill=DEN, outline=VANG, width=12)
        for i in range(7): w = 340 - i * 34; y = DAT - i * 66; d.polygon([(c - w / 2, y - 26), (c + w / 2, y - 26), (c + w / 2 - 16, y), (c - w / 2 + 16, y)], fill=(204, 170, 122), outline=NAU)
        may_dac(d, c - 330, 560, 190); may_dac(d, c + 330, 610, 190)
    elif k == 'nhiemvu':   # nhiệm vụ đường: điện rộng, mặt trước là bảng thẻ treo; CHUÔNG ĐỒNG khổng lồ lơ lửng trên nóc, quạt lệnh bài bay quanh
        d.rectangle((c - 360, DAT - 280, c + 360, DAT), fill=TUONG); d.rectangle((c - 310, DAT - 250, c + 310, DAT - 90), fill=NAU)
        for r in range(2):
            for i in range(10): x = c - 280 + i * 62; d.rectangle((x - 20, DAT - 240 + r * 76, x + 20, DAT - 182 + r * 76), fill=[VANG, KEM, DO][(i + r) % 3])
        for x in (-345, -115, 115, 345): d.rectangle((c + x - 14, DAT - 280, c + x + 14, DAT), fill=DO)
        mai(d, c, DAT - 400, 760, 130)
        d.polygon([(c - 60, 210), (c + 60, 210), (c + 95, 400), (c + 130, 430), (c - 130, 430), (c - 95, 400)], fill=DONG); d.ellipse((c - 60, 165, c + 60, 255), fill=DONG); d.ellipse((c - 24, 120, c + 24, 178), outline=NAU, width=12); d.rectangle((c - 98, 350, c + 98, 366), fill=NAU); d.ellipse((c - 22, 425, c + 22, 468), fill=NAU)
        for a in (200, 222, 244, 296, 318, 340): x = c + math.cos(math.radians(a)) * 300; y = 430 + math.sin(math.radians(a)) * 300; d.rounded_rectangle((x - 26, y - 42, x + 26, y + 42), 10, fill=VANG, outline=NAU, width=5)
        for x in (c - 180, c + 10, c + 190): nguoi(d, x, DAT, 100)
    elif k == 'tubao':   # tụ bảo lâu: kho vuông ba tầng mở tách thành ba khối lơ lửng chồng nhau, gương đồng khổng lồ như hào quang sau nóc, rương vàng ở cửa
        cy = 300; d.ellipse((c - 230, cy - 230, c + 230, cy + 230), fill=(206, 164, 92), outline=DONG, width=34); d.ellipse((c - 150, cy - 150, c + 150, cy + 150), outline=NAU, width=5)
        y = nha(d, c, DAT, 440, 160, 1, 4); d.rectangle((c - 110, DAT - 5, c + 110, DAT), fill=NAU)
        for w, h in ((340, 110), (230, 90)): y -= 36; d.rectangle((c - w * .56, y - 12, c + w * .56, y), fill=DONG); y = nha(d, c, y - 12, w, h, 1, 3, False)
        for x in (c - 330, c + 330):
            d.rectangle((x - 80, DAT - 75, x + 80, DAT), fill=GO, outline=VANG, width=8); d.polygon([(x - 80, DAT - 80), (x + 80, DAT - 80), (x + 70, DAT - 160), (x - 70, DAT - 160)], fill=(104, 60, 36))
            for i in range(5): d.ellipse((x - 70 + i * 26, DAT - 110, x - 34 + i * 26, DAT - 70), fill=VANG)
    elif k == 'luyenkhi':   # luyện khí đường: lò rèn xây trong NÚI LỬA nhỏ (miệng núi là ống khói, dung nham chảy), BÚA khổng lồ lơ lửng trên đe, kiếm mới treo hàng trên không
        da(d, [(c - 420, DAT), (c + 120, DAT), (c - 40, 470), (c - 70, 400), (c - 220, 400), (c - 250, 470)], (92, 70, 54)); lua(d, c - 145, 405, 62, 190)
        d.polygon([(c - 165, 400), (c - 120, 400), (c - 110, 520), (c - 130, 610), (c - 160, 520)], fill=(222, 110, 44))
        d.rounded_rectangle((c - 270, DAT - 230, c - 30, DAT + 60), 110, fill=(228, 120, 46)); d.rectangle((c - 280, DAT, c - 20, DAT + 70), fill=G); mai(d, c - 150, DAT - 330, 340, 100)
        ex = c + 270; d.polygon([(ex - 130, DAT - 150), (ex + 110, DAT - 150), (ex + 110, DAT - 110), (ex + 45, DAT - 90), (ex + 70, DAT), (ex - 70, DAT), (ex - 45, DAT - 90), (ex - 90, DAT - 110)], fill=(70, 58, 52)); d.rectangle((ex - 120, DAT - 168, ex + 130, DAT - 150), fill=(226, 112, 48))
        d.rounded_rectangle((ex - 115, 450, ex + 115, 600), 14, fill=(112, 92, 76)); d.rectangle((ex - 125, 490, ex + 125, 512), fill=DONG); d.rectangle((ex - 20, 250, ex + 20, 450), fill=GO); d.ellipse((ex - 28, 225, ex + 28, 275), fill=DONG)
        for x, m_ in ((c - 400, 400), (c - 330, 330), (c + 20, 330), (c + 100, 400)): kiem_dung(d, x, m_, 230, 28)
    elif k == 'lieuthuong':   # liệu thương viện: đình tròn trên ĐOÁ SEN khổng lồ lơ lửng, dưới là ao linh tuyền, giọt nước bay ngược lên sen, hai hồ lô thuốc treo
        d.ellipse((c - 330, DAT - 80, c + 330, DAT + 10), fill=(150, 120, 86)); d.ellipse((c - 300, DAT - 72, c + 300, DAT - 6), fill=NUOC)
        cy = 640
        for x, w, h in ((-300, 150, 130), (300, 150, 130), (-180, 170, 190), (180, 170, 190), (0, 200, 220)):
            d.polygon([(c + x * .35, cy + 70), (c + x - w * .55, cy - 10), (c + x * 1.15, cy - h), (c + x + w * .55, cy - 10)], fill=(214, 150, 112), outline=(140, 72, 52))
        d.polygon([(c - 220, cy), (c + 220, cy), (c + 60, cy + 95), (c - 60, cy + 95)], fill=(196, 126, 92))
        top = cy - 100; d.rectangle((c - 200, top - 10, c + 200, top + 14), fill=DONG); d.rectangle((c - 150, top - 160, c + 150, top - 10), fill=TUONG); d.ellipse((c - 48, top - 120, c + 48, top - 24), fill=GO)
        for x in (-150, -80, 80, 150): d.rectangle((c + x - 9, top - 160, c + x + 9, top - 10), fill=DO)
        mai(d, c, top - 270, 400, 120); mai(d, c, top - 340, 220, 90); d.ellipse((c - 22, top - 385, c + 22, top - 335), fill=VANG)
        for k_ in (-1, 1):
            x = c + k_ * 250; d.line([(c + k_ * 200, top - 180), (x, top - 180)], fill=NAU, width=5); d.line([(x, top - 180), (x, top - 140)], fill=NAU, width=5); d.ellipse((x - 22, top - 145, x + 22, top - 103), fill=VANG); d.ellipse((x - 34, top - 115, x + 34, top - 50), fill=VANG)
        for x, y in ((-90, 780), (0, 755), (90, 780)): d.polygon([(c + x - 18, y + 18), (c + x, y - 24), (c + x + 18, y + 18)], fill=NUOC); d.ellipse((c + x - 18, y, c + x + 18, y + 36), fill=NUOC)
    elif k == 'tinhthat':   # tu luyện thất: cột đá cao chẻ thành BỐN KHỐI ĐÁ tách rời lơ lửng, mỗi khối một hang cửa tròn dán phù; đỉnh có đạo sĩ ngồi thiền trước vầng hào quang
        for i, (x, y, w, h) in enumerate(((c, DAT, 480, 190), (c - 110, 650, 290, 150), (c + 130, 560, 280, 150), (c, 350, 260, 110))):
            da(d, [(x - w * .5, y - h * .8), (x - w * .32, y - h), (x + w * .34, y - h), (x + w * .5, y - h * .75), (x + w * .42, y if i == 0 else y - h * .2), (x + (w * .42 if i == 0 else w * .08), y + (0 if i == 0 else h * .35)), (x - (w * .42 if i == 0 else w * .1), y + (0 if i == 0 else h * .3)), (x - w * .42, y if i == 0 else y - h * .2)], [NUI, (130, 100, 70)][i % 2])
            for xx in ((x - 120, x + 120) if i == 0 else (x,) if i < 3 else ()):
                r = 52; yy = y - h * .5; d.ellipse((xx - r, yy - r, xx + r, yy + r), fill=DA, outline=DEN, width=8); d.rectangle((xx - 12, yy - 38, xx + 12, yy + 38), fill=VANG); d.line([(xx, yy - 26), (xx, yy + 26)], fill=DO, width=5)
        vong_dac(d, c, 165, 110, 110, 22); thien(d, c, 240, 62)
    elif k == 'dienvo':   # diễn võ trường: đài đá tròn bậc thấp; bia KIẾM khổng lồ cắm giữa, quạt 8 kiếm lơ lửng xoè hai bên; mộc nhân và giá binh khí
        d.polygon([(c - 430, DAT), (c + 430, DAT), (c + 390, DAT - 40), (c - 390, DAT - 40)], fill=(176, 144, 102)); d.polygon([(c - 370, DAT - 40), (c + 370, DAT - 40), (c + 330, DAT - 76), (c - 330, DAT - 76)], fill=(204, 170, 122))
        kiem_dung(d, c, DAT - 76, 720, 100)
        for i, x in enumerate((110, 180, 250, 320)):
            for k_ in (-1, 1): kiem_dung(d, c + k_ * (x + 20), 560 - i * 46, 250, 28)
        for k_ in (-1, 1):
            x = c + k_ * 180; d.rectangle((x - 18, DAT - 230, x + 18, DAT - 76), fill=GO); d.ellipse((x - 24, DAT - 275, x + 24, DAT - 225), fill=(170, 120, 72)); d.rectangle((x - 64, DAT - 200, x + 64, DAT - 184), fill=GO); d.rectangle((x - 54, DAT - 150, x + 54, DAT - 136), fill=GO)
            x = c + k_ * 300; d.rectangle((x - 50, DAT - 150, x + 50, DAT - 138), fill=DO)
            for dx in (-40, -14, 14, 40): d.rectangle((x + dx - 5, DAT - 250, x + dx + 5, DAT - 76), fill=GO); d.polygon([(x + dx - 11, DAT - 245), (x + dx + 11, DAT - 245), (x + dx, DAT - 290)], fill=DA)
    elif k == 'linhdien':   # linh điền: BA THỬA RUỘNG trên ba đảo đất bay xếp bậc, nước linh tuyền chảy từ đảo này sang đảo kia, dược thảo đỏ / vàng, chòi tranh
        for x, y, w in ((c - 210, 330, 360), (c + 200, 520, 400), (c - 130, 730, 520)):
            dao(d, x, y, w, w * .36); d.rectangle((x - w / 2, y - 16, x + w / 2, y + 10), fill=(150, 112, 70))
            n = int(w // 60)
            for i in range(n):
                xx = x - w / 2 + (i + .5) * w / n
                if y == 330 and i < 3: continue
                m = [DO, VANG, (214, 140, 84)][i % 3]
                for dx in (-30, -15, 15, 30): d.polygon([(xx - 5, y - 14), (xx + 5, y - 14), (xx + dx, y - 58)], fill=(124, 100, 56))
                if i % 3 == 1: d.rectangle((xx - 6, y - 70, xx + 6, y - 14), fill=(170, 120, 76)); d.pieslice((xx - 34, y - 104, xx + 34, y - 44), 180, 360, fill=(176, 84, 48)); d.arc((xx - 24, y - 92, xx + 24, y - 50), 190, 350, fill=VANG, width=5)
                else:
                    d.rectangle((xx - 4, y - 76, xx + 4, y - 14), fill=(124, 100, 56))
                    for g_ in (200, 235, 270, 305, 340): t_ = math.radians(g_); d.polygon([(xx, y - 68), (xx + math.cos(t_ - .3) * 24, y - 72 + math.sin(t_ - .3) * 24), (xx + math.cos(t_) * 40, y - 72 + math.sin(t_) * 40), (xx + math.cos(t_ + .3) * 24, y - 72 + math.sin(t_ + .3) * 24)], fill=m)
        x = c - 300; d.rectangle((x - 60, 230, x + 60, 314), fill=TUONG); d.rectangle((x - 20, 256, x + 20, 314), fill=GO); d.polygon([(x - 100, 235), (x + 100, 235), (x + 24, 140), (x - 24, 140)], fill=(190, 148, 84))
        d.polygon([(c - 46, 336), (c - 14, 336), (c + 40, 505), (c + 6, 505)], fill=NUOC); d.polygon([(c + 10, 530), (c + 46, 530), (c + 70, 715), (c + 30, 715)], fill=NUOC)
    elif k == 'linhthu':   # linh thú phong: mỏm đá có ba cửa hang tròn; trên đỉnh một TRỨNG LINH THÚ khổng lồ có vân lơ lửng trên ổ cành; hạc đậu, kỳ lân con ngó ra, lồng và máng
        da(d, [(c - 400, DAT), (c + 400, DAT), (c + 360, 700), (c + 250, 620), (c + 190, 520), (c - 190, 520), (c - 270, 640), (c - 370, 720)], NUI)
        d.polygon([(c - 190, 520), (c + 190, 520), (c + 240, 455), (c - 240, 455)], fill=GO)
        for i in range(8): d.line([(c - 240 + i * 60, 450 - (i % 2) * 20), (c - 170 + i * 50, 510)], fill=(170, 124, 72), width=10)
        d.ellipse((c - 130, 70, c + 130, 420), fill=(222, 184, 124), outline=NAU, width=8)
        for x, y, r in ((-50, 180, 26), (44, 140, 20), (60, 260, 32), (-60, 310, 30), (0, 235, 16)): d.ellipse((c + x - r, y - r, c + x + r, y + r), fill=(170, 92, 54))
        for k_ in (-1, 1): d.polygon([(c + k_ * 170, 330), (c + k_ * 225, 280), (c + k_ * 215, 360)], fill=(130, 100, 70)); d.polygon([(c + k_ * 210, 210), (c + k_ * 255, 180), (c + k_ * 240, 240)], fill=(130, 100, 70))
        for x, y, r in ((-230, 800, 58), (230, 790, 58)): d.ellipse((c + x - r, y - r, c + x + r, y + r), fill=DEN, outline=DA2, width=10)
        d.rounded_rectangle((c - 105, 660, c + 105, DAT + 60), 100, fill=DEN); d.rectangle((c - 115, DAT, c + 115, DAT + 70), fill=G)
        d.ellipse((c - 46, 780, c + 46, 862), fill=(196, 140, 74)); d.rectangle((c - 36, 840, c + 36, DAT), fill=(196, 140, 74))
        for e in (-1, 1): d.line([(c + e * 22, 790), (c + e * 44, 735)], fill=VANG, width=10); d.ellipse((c + e * 18 - 7, 808, c + e * 18 + 7, 824), fill=DEN)
        x = c - 310; d.ellipse((x - 36, 622, x + 36, 672), fill=KEM); d.line([(x + 26, 636), (x + 50, 566)], fill=KEM, width=12); d.ellipse((x + 38, 550, x + 66, 576), fill=DO); d.line([(x + 64, 564), (x + 96, 572)], fill=NAU, width=6); d.line([(x, 668), (x, 706)], fill=NAU, width=7)
    elif k == 'huyettri':   # huyết trì: ao máu giữa vòng cột đen; CẦU MÁU khổng lồ lơ lửng bị xích vào cột, hai dòng máu cuộn ngược từ ao lên cầu; sọ thú trước ao
        for k_ in (-1, 1):
            for x, h in ((390, 470), (290, 620)): d.polygon([(c + k_ * x - 34, DAT - 30), (c + k_ * x + 34, DAT - 30), (c + k_ * x + 22, DAT - h), (c + k_ * x, DAT - h - 60), (c + k_ * x - 22, DAT - h)], fill=(64, 50, 48))
        d.polygon([(c - 440, DAT), (c + 440, DAT), (c + 400, DAT - 80), (c - 400, DAT - 80)], fill=(84, 66, 58)); d.ellipse((c - 350, DAT - 110, c + 350, DAT - 24), fill=(126, 34, 30))
        for k_ in (-1, 1): d.polygon([(c + k_ * 150, DAT - 80), (c + k_ * 90, DAT - 80), (c + k_ * 40, DAT - 330), (c + k_ * 90, DAT - 380), (c + k_ * 120, DAT - 250)], fill=(140, 40, 34))
        cy = 370; d.ellipse((c - 165, cy - 165, c + 165, cy + 165), fill=(140, 36, 32)); d.ellipse((c - 110, cy - 120, c - 30, cy - 50), fill=(182, 76, 58))
        for k_ in (-1, 1): xich(d, (c + k_ * 150, cy - 40), (c + k_ * 290, 320), 8); xich(d, (c + k_ * 150, cy + 60), (c + k_ * 390, 480), 12)
        so_lau(d, c, DAT - 70, 62)
    else:
        return None
    return im

if __name__ == '__main__':
    KS = sys.argv[1:] or ('inn tea tuu board taphoa laibuon tram camdo vay quanphu shop doilt ghost amhoi loidai thuongcac truyen sonmon nghisu nhiemvu '
                         'tangkinh tubao danphong luyenkhi lieuthuong tinhthat dienvo linhdien linhthu huyettri luyenhon').split()
    L = []
    for k in KS:
        im = ve(k)
        if im is None: print('chưa có phác:', k); continue
        im.save(OD + k + '.png'); L.append((k, im))
    if L:
        out = Image.new('RGB', (256 * min(6, len(L)), 256 * ((len(L) + 5) // 6)), (255, 255, 255))
        for i, (k, im) in enumerate(L): out.paste(im.resize((256, 256)), ((i % 6) * 256, (i // 6) * 256))
        out.save(OD + 'soat.jpg', quality=85); print('phác', len(L))
