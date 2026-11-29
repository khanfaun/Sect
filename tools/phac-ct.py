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
    elif k == 'shop':   # lầu chợ cổng tròn trên đất; biển hiệu = hồ lô báu khổng lồ lơ lửng nhả mây; hộp ngọc nhỏ bay quanh
        y = nha(d, c, DAT, 420, 170, 2, 4, False); d.ellipse((c - 70, DAT - 150, c + 70, DAT + 10), fill=GO)
        for i in range(6): phu(d, c - 190 + i * 76, DAT - 168, 60)
        gy = y - 170; d.ellipse((c - 70, gy - 20, c + 70, gy + 120), fill=VANG); d.ellipse((c - 46, gy - 110, c + 46, gy - 10), fill=VANG); d.rectangle((c - 12, gy - 136, c + 12, gy - 104), fill=GO)
        may(d, c - 150, gy - 150, 200); may(d, c + 150, gy - 120, 180)
        for a in (160, 200, 340, 20): x = c + math.cos(math.radians(a)) * 280; yy = gy + 40 + math.sin(math.radians(a)) * 60; d.rectangle((x - 26, yy - 20, x + 26, yy + 20), fill=(205, 175, 120)); d.line([(x - 26, yy), (x + 26, yy)], fill=VANG, width=4)
    elif k == 'doilt':   # tháp treo NGƯỢC dưới khối linh thạch khổng lồ lơ lửng; vòng sáng quanh tinh thể
        tinh(d, c, 300, 170); vong(d, c, 300, 260, 70); thap(d, c, 470, 240, 3, nguoc=True)
        for i in range(7): tinh(d, c - 300 + i * 100, DAT - 30, 30)
        nen(d, c, DAT, 520, 20)
    elif k == 'truyen':   # bệ tròn, ba vòng phù văn chồng tầng lơ lửng, cột sáng lên trời
        d.ellipse((c - 330, DAT - 90, c + 330, DAT + 10), fill=DA); d.ellipse((c - 300, DAT - 100, c + 300, DAT - 10), fill=(190, 180, 160))
        for i in range(8): a = math.pi * 2 * i / 8; x = c + math.cos(a) * 300; y = DAT - 55 + math.sin(a) * 45; d.rectangle((x - 14, y - 90, x + 14, y), fill=DA2); tinh(d, x, y - 110, 22)
        d.rectangle((c - 60, 80, c + 60, DAT - 60), fill=(245, 235, 200))
        for i, (ry, rx) in enumerate([(DAT - 250, 260), (DAT - 420, 200), (DAT - 570, 140)]): vong(d, c, ry, rx, rx * 0.22, SANG, 10)
    # ---------------- tông môn: phi vật lý ----------------
    elif k == 'nghisu':   # đại điện trên ĐẢO ĐÁ LỚN lơ lửng (chóp đá sâu, rễ treo), thác chảy NGƯỢC lên trời, hai đảo nhỏ nối xích, mây dưới đảo
        dao(d, c, 520, 700, 380); nha(d, c, 510, 460, 150, 2, 6); d.rectangle((c - 30, 500, c + 30, 520), fill=DO)
        for x in (c - 320, c + 320): d.rectangle((x - 14, 80, x + 14, 520), fill=(205, 190, 150))
        dao(d, c - 400, 300, 160, 110); thap(d, c - 400, 292, 90, 2); dao(d, c + 400, 260, 160, 110); thap(d, c + 400, 252, 90, 2)
        xich(d, (c - 330, 320), (c - 250, 500)); xich(d, (c + 330, 280), (c + 250, 500)); may(d, c - 180, 930, 400); may(d, c + 200, 960, 380)
    elif k == 'tangkinh':   # tháp bảy tầng, bốn tầng trên tách rời lệch nhau lơ lửng, sách và ngọc giản bay quanh
        y = thap(d, c, DAT, 300, 3); thap(d, c + 20, y - 70, 220, 4, gian=55, lech=12)
        for i in range(8): a = math.pi * 2 * i / 8; x = c + math.cos(a) * 280; yy = 300 + math.sin(a) * 90; d.rectangle((x - 26, yy - 18, x + 26, yy + 18), fill=(230, 220, 190)); d.line([(x, yy - 18), (x, yy + 18)], fill=GO, width=3)
        vong(d, c, 300, 280, 90, SANG, 5)
    elif k == 'danphong':   # điện phía sau; sân trước: lò đan khổng lồ lơ lửng trên vòng phù văn, lửa cháy dưới lò, đan bay quanh
        nha(d, c, DAT - 230, 480, 150, 2, 5); d.rectangle((c - 280, DAT - 240, c + 280, DAT - 220), fill=DA)
        d.ellipse((c - 230, DAT - 70, c + 230, DAT + 10), outline=SANG, width=8); d.ellipse((c - 170, DAT - 55, c + 170, DAT - 5), outline=SANG, width=5)
        lo_dan(d, c, DAT - 170, 105)
        for i in range(5): x = c - 80 + i * 40; d.polygon([(x - 18, DAT - 40), (x + 18, DAT - 40), (x, DAT - 110 - (i % 2) * 30)], fill=(230, 140, 50))
        khoi(d, c - 30, DAT - 280, 140); khoi(d, c + 40, DAT - 280, 120)
        for i in range(6): a = math.pi * 2 * i / 6; d.ellipse((c + math.cos(a) * 250 - 15, DAT - 180 + math.sin(a) * 70 - 15, c + math.cos(a) * 250 + 15, DAT - 180 + math.sin(a) * 70 + 15), fill=SANG)
    elif k == 'luyenhon':   # tháp đen liền khối trên tảng đá đen, sau lưng là vòng cờ hồn lớn như hào quang, lửa ma dưới chân
        vong(d, c, 430, 330, 330, (120, 100, 110), 10)
        for i in range(12):
            a = math.pi * 2 * i / 12; x = c + math.cos(a) * 330; yy = 430 + math.sin(a) * 330
            d.line([(x, yy - 60), (x, yy + 60)], fill=DA2, width=5); d.polygon([(x, yy - 60), (x + 30, yy - 50), (x + 26, yy + 50), (x, yy + 40)], fill=(200, 185, 160))
        d.polygon([(c - 260, DAT), (c + 260, DAT), (c + 200, DAT - 70), (c - 200, DAT - 70)], fill=(56, 44, 44))
        y = DAT - 70
        for i in range(4): ww = 280 - 44 * i; y = nha(d, c, y, ww, ww * 0.42, 1, 3, i == 0, (72, 60, 62)) + 12
        for i in range(6): x = c - 250 + i * 100; d.polygon([(x - 16, DAT - 60), (x + 16, DAT - 60), (x, DAT - 130)], fill=(110, 150, 170))
    else:
        return None
    return im

if __name__ == '__main__':
    KS = sys.argv[1:] or ['inn', 'tea', 'tuu', 'board', 'shop', 'doilt', 'truyen', 'nghisu', 'tangkinh', 'danphong', 'luyenhon']
    L = []
    for k in KS:
        im = ve(k)
        if im is None: print('chưa có phác:', k); continue
        im.save(OD + k + '.png'); L.append((k, im))
    if L:
        out = Image.new('RGB', (256 * min(6, len(L)), 256 * ((len(L) + 5) // 6)), (255, 255, 255))
        for i, (k, im) in enumerate(L): out.paste(im.resize((256, 256)), ((i % 6) * 256, (i // 6) * 256))
        out.save(OD + 'soat.jpg', quality=85); print('phác', len(L))
