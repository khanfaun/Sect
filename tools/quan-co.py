# Địa điểm kiểu QUÂN CỜ / mô hình đặt lên tấm bản đồ (thử 2026-11-29):
#   mỗi nơi là một mô hình nhỏ đứng trên bệ đất mỏng, MỌI quân cùng một góc máy; vẽ 9 quân trên một ảnh nền xanh (nhanh),
#   tách nền trước rồi khử xanh (tools/hinh-roi.py), ghép lên bản đồ gốc (Hidden-map - Backup) ở chỗ hợp lý.
#   Hai kiểu: muc = nét mực + màu nước như bản đồ;  mau = không nét mực, tô màu mềm nhưng cùng tông / không khí bản đồ.
#   python tools/quan-co.py dat <quận>               -> work/quan-co/q<quận>/dat.json (chỗ đặt từng nơi + lý do), dat-xem.jpg
#   python tools/quan-co.py ve <quận> <muc|mau>      -> bảng 3×3 -> quân rời q<quận>/<kiểu>/<id>.png
#   python tools/quan-co.py ghep <quận> <muc|mau>    -> q<quận>/ghep-<kiểu>.jpg
import sys, os, json, math, importlib.util
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from scipy import ndimage as ndi
Image.MAX_IMAGE_PIXELS = None
A = sys.argv[1:]; sys.argv = ['x']
def nap(t, p):
    s = importlib.util.spec_from_file_location(t, p); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
hr = nap('hr', 'tools/hinh-roi.py')
GOC = 'src/assets-goc/ban-do/Hidden-map - Backup.webp'; WW, WH = 3556, 2000

# ---------- góc máy + bệ: CHUNG cho mọi quân ----------
CAM = ("CAMERA (identical for every piece): a fixed three-quarter front view from the south, the camera raised 35 degrees above the ground and looking down at the model; "
       "every model is placed SQUARE to the camera: its MAIN FACADE and MAIN GATE face the viewer directly, its front edge runs parallel to the bottom of the image, "
       "the model is NOT turned, NOT rotated, NOT seen from a corner; NO isometric diagonal, NO side view, NO top-down view; light falls from the upper left.")
BE = ("Each place is a small handcrafted TABLETOP MINIATURE / game piece on a VERY THIN flat OVAL base (always a rounded oval, never square): a paper-thin slab of packed earth, only about 2 millimetres thick, "
      "its front edge just a thin line, the base only slightly larger than the model. Everything of the place sits on top of the base; nothing hangs outside it.")
# cỡ từng loại (nói thẳng trong lời tả) + tỉ lệ bề ngang quân khi ghép
QUY = {
  'tong': ("SIZE: the LARGEST piece of all — a whole sect mountain with 8 to 12 halls and pagodas, filling its entire cell", 1.0),
  'thanh': ("SIZE: LARGE — a walled city with about 12 to 20 roofs inside the walls, filling most of its cell", 0.9),
  'tuthanh': ("SIZE: LARGE — a walled immortal city with about 10 to 15 buildings, filling most of its cell", 0.9),
  'tutran': ("SIZE: MEDIUM — 5 to 7 buildings, about two thirds of its cell", 0.7),
  'ma': ("SIZE: MEDIUM — 4 to 6 buildings, about two thirds of its cell", 0.7), 'ai': ("SIZE: MEDIUM, about two thirds of its cell", 0.7),
  'tran': ("SIZE: SMALL — only 4 to 6 small houses, about half of its cell", 0.55), 'cho': ("SIZE: SMALL — 4 or 5 stalls, about half of its cell", 0.5),
  'dam': ("SIZE: SMALL — 3 or 4 stilt houses, about half of its cell", 0.5),
}
QUY_NHO = ("SIZE: TINY — a single small feature, about one third of its cell", 0.38)
def quy(t): return QUY.get(t, QUY_NHO)
KIEU = {
  'muc': "Style: exactly like image 2, an antique hand-painted Chinese fantasy map: brown-black ink outlines with ink-wash shading and soft sepia, ochre and muted olive colors.",
  'mau': ("Style: NO ink outlines and NO line art at all; soft painterly color modelling with gentle light and shadow, like a hand-painted miniature, "
          "but using exactly the color palette, tone and mood of image 2: warm sepia, ochre, faded olive green, grey-blue roofs, aged paper warmth, low saturation."),
}
MO = {  # mô tả từng loại nơi
  'thanh': "a walled ancient Chinese city: crenellated stone walls with a gate tower, corner towers, a palace hall and a pagoda inside, many tiled roofs",
  'tuthanh': "an immortal cultivators' city: walls with a tall gate, multi-storey pagoda halls, a floating pavilion above, a few pines",
  'tran': "a small village: five or six tiled-roof houses around a lane, a memorial gateway, a few trees",
  'tutran': "a cultivators' market town: a two-storey hall with a spirit banner, a few houses and stalls, a stone gateway",
  'cho': "a market square with cloth-awning stalls and lanterns", 'tong': "a grand immortal sect on a steep mountain peak: tiers of palace halls and a pagoda up the slope, a long stone stairway from a gateway at the foot, a waterfall",
  'ancu': "a hermit's thatched hut with a small garden under a leaning pine", 'khoang': "a spirit-stone mine: a timber-framed mine entrance in a rock face, rail cart, piles of glowing ore crystals",
  'dong': "a cave mouth in a rocky outcrop with twisted pines", 'dongthien': "a cave grotto with a glowing entrance and a tiny shrine",
  'phe': "the ruins of a small abandoned village: roofless walls and broken beams", 'ditich': "ancient ruins: broken stone pillars and a toppled archway",
  'bicanh': "a secret realm gate: a round stone moon-gate with a swirling misty vortex inside, standing stones around it",
  'como': "an ancient tomb: a grass mound with a stone stele and stone guardian statues", 'yeusao': "a demon beast den: a dark thorny lair among bones and jagged rocks",
  'ma': "a demonic cult hall: dark spiky roofs, skull banners, red lanterns", 'sao': "a beast lair cave with claw-marked rocks and bones",
  'linhdia': "a spirit spring: a small glowing pond with lotus and a stone lantern", 'duoc': "a medicinal herb garden: neat herb terraces and a drying shed",
  'dam': "a marsh hamlet: stilt houses among reeds by a small pool", 'ai': "a fortified mountain pass gate between two cliffs",
  'thien': "a floating sky island with a pavilion", 'nui': "a small steep rocky mountain peak with pines", 'rung': "a dense grove of pine and broadleaf trees",
  'hoang': "a barren wasteland patch with dead trees and scattered rocks",
}
BO = {'song', 'bien'}   # nơi là mặt nước: không làm quân cờ

def nap_noi(q):
    B = json.load(open(f'work/quan-{q}/bocuc.json', encoding='utf-8'))
    return [n for n in B['noi'] if n['t'] not in BO]

def rong_quan(n):   # bề ngang quân cờ (đơn vị thế giới) theo cỡ nơi
    return float(np.clip(math.sqrt(n['o']) * 30 * (1.25 if n['t'] in ('tong', 'thanh', 'tuthanh') else 1.0), 58, 210))

# ---------- chỗ đặt hợp lý ----------
def dat(q):
    G = Image.open(GOC).convert('RGB'); gw, gh = G.size; bx, by = gw / WW, gh / WH
    tt = np.asarray(Image.open('work/tien-canh/mask-tt.png' if os.path.exists('work/tien-canh/mask-tt.png') else 'src/assets-goc/dia-diem-roi/du-lieu/mask-tt.webp').convert('L')) > 127           # vật nhô (núi, cây, đá)
    g = np.asarray(G, np.float32); r_, g_, b_ = g[..., 0], g[..., 1], g[..., 2]
    nuoc = ndi.binary_opening((b_ - r_ > -12) & (g.mean(2) > 120), iterations=3)          # mặt nước: xám xanh, không ngả vàng như giấy
    nui = ndi.binary_opening(tt, iterations=3)
    L = nap_noi(q); da = []; out = []
    for n in sorted(L, key=lambda n: -n['o']):
        W = rong_quan(n); cx0 = np.mean([p[0] for p in n['xy']]); cy0 = np.mean([p[1] for p in n['xy']]) + 12
        tot = None
        for dy in range(-40, 41, 6):
            for dx in range(-50, 51, 6):
                fx, fy = cx0 + dx, cy0 + dy
                # nền bệ: elip rộng 0.8W, cao 0.22W quanh chân; dải trước chân: cao 0.35W
                X0, X1 = int((fx - W * 0.4) * bx), int((fx + W * 0.4) * bx); Y0, Y1 = int((fy - W * 0.16) * by), int((fy + W * 0.04) * by)
                F0 = int((fy + W * 0.04) * by); F1 = int((fy + W * 0.35) * by)
                if X0 < 0 or Y0 < 0 or X1 >= gw or F1 >= gh: continue
                p_nui = nui[Y0:Y1, X0:X1].mean(); p_nuoc = nuoc[Y0:Y1, X0:X1].mean(); p_truoc = nui[F0:F1, X0:X1].mean()
                chong = max([0] + [max(0, min(fx + W / 2, o[0] + o[2] / 2) - max(fx - W / 2, o[0] - o[2] / 2)) * max(0, min(fy, o[1]) - max(fy - W * 0.7, o[1] - o[2] * 0.7)) / (W * W * 0.7) for o in da])
                d = math.hypot(dx, dy) / 50
                s = p_nui * (0.8 if n['t'] in ('tong', 'nui', 'ai') else 6) + p_nuoc * 8 + p_truoc * 3 + chong * 6 + d * 0.6
                if tot is None or s < tot[0]: tot = (s, fx, fy, p_nui, p_nuoc, p_truoc, chong)
        s, fx, fy, a, b, c, ch = tot
        ly = []
        if a > 0.15 and n['t'] not in ('tong', 'nui', 'ai'): ly.append('chân dính núi/cây %.0f%%' % (a * 100))
        if b > 0.1: ly.append('chân dính nước %.0f%%' % (b * 100))
        if c > 0.3: ly.append('phía trước có núi %.0f%%' % (c * 100))
        if ch > 0.2: ly.append('chồng quân khác')
        da.append((fx, fy, W)); out.append({'id': n['id'], 't': n['t'], 'o': n['o'], 'x': round(fx, 1), 'y': round(fy, 1), 'w': round(W, 1), 'diem': round(s, 2), 'loi': ly})
    os.makedirs(f'work/quan-co/q{q}', exist_ok=True); json.dump(out, open(f'work/quan-co/q{q}/dat.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
    return out

def khung(q):  # khung cắt quận (đơn vị thế giới) bao mọi quân
    f_ = f'work/quan-co/q{q}/dat.json'
    D = json.load(open(f_ if os.path.exists(f_) else f'src/assets-goc/dia-diem-roi/du-lieu/dat-q{q}.json', encoding='utf-8'))
    x0 = min(d['x'] - d['w'] for d in D); x1 = max(d['x'] + d['w'] for d in D); y0 = min(d['y'] - d['w'] * 1.2 for d in D); y1 = max(d['y'] + d['w'] * 0.4 for d in D)
    return max(0, x0), max(0, y0), min(WW, x1), min(WH, y1)

# ---------- vẽ 9 quân / ảnh ----------
SO = 3; O = 448     # lưới 3×3, mỗi ô 448 -> ảnh 1344
def ve(q, kieu):
    m = nap('m', 'tools/quan-ve.py'); lo = nap('lo', 'tools/quan-ve-lo.py')
    D = json.load(open(f'work/quan-co/q{q}/dat.json', encoding='utf-8')); od = f'work/quan-co/q{q}/{kieu}/'; os.makedirs(od, exist_ok=True)
    REF = ('work/quan-5/ref-phong.png' if __import__('os').path.exists('work/quan-5/ref-phong.png') else 'src/assets-goc/dia-diem-roi/mau/ref-phong.webp'); lo.up(REF)
    for b in range(0, len(D), SO * SO):
        nhom = D[b:b + SO * SO]
        # ảnh 1 = tờ xanh có lưới 3×3 + elip mờ đánh dấu chỗ bệ (to nhỏ theo cỡ quân) -> Qwen giữ đúng thứ tự, đúng ô
        bg = Image.new('RGB', (SO * O, SO * O), (0, 255, 0)); d = ImageDraw.Draw(bg); wmax = max(x['w'] for x in nhom)
        for i, x in enumerate(nhom):
            cx, cy = (i % SO) * O + O / 2, (i // SO) * O + O * 0.74; rw = O * 0.44 * quy(x['t'])[1]
            d.ellipse((cx - rw, cy - rw * 0.24, cx + rw, cy + rw * 0.24), fill=(0, 225, 0))
        lay = od + f'luoi-{b // 9}.png'; bg.save(lay); lo.up(lay)
        BT = ['', ' Make it clearly different from the other pieces of the same kind: different layout and shape of the base.', ' Another distinct variation: asymmetric layout, different roof heights.']
        dem = {}; bt = []
        for x in nhom: dem[x['t']] = dem.get(x['t'], -1) + 1; bt.append(BT[min(dem[x['t']], 2)])
        ds = ' '.join(f"Cell {i + 1} ({['top', 'middle', 'bottom'][i // SO]} row, {['left', 'center', 'right'][i % SO]}): {MO.get(x['t'], MO['phe'])}"
                      + '. ' + quy(x['t'])[0] + '.' + bt[i] for i, x in enumerate(nhom))
        P = (f"Image 1 is a green sheet divided into a 3 by 3 grid of cells with a faint oval in each used cell. Image 2 is a sample of an antique Chinese fantasy world map (style reference only). "
             f"Draw {len(nhom)} SEPARATE miniature pieces, exactly one centered in each cell, each standing on the oval of its cell, clearly apart from each other with plain green between them; "
             f"cells without an oval stay empty green. {BE} {CAM} {KIEU[kieu]} {NO_XANH} {ds} "
             "Background: flat solid pure chroma-key green (#00FF00) everywhere around and between the pieces; no grid lines drawn, no text, no shadows on the background.")
        ra = od + f'bang-{b // 9}.png'
        if not os.path.exists(ra) or os.environ.get('VE_LAI'): lo.chay(m.wf(os.path.basename(lay), P, int(os.environ.get('SEED', 17)) + b, f'qc{q}-{kieu}-{b // 9}', img2=os.path.basename(REF), res=SO * O), ra)
        cat(ra, nhom, od)
        print(kieu, 'bảng', b // 9, 'xong', flush=True)

def cat(ra, nhom, od):
    """Bảng -> tách nền (trước) -> khử xanh (sau) -> mỗi ô một quân (mảng lớn nhất có tâm trong ô)."""
    im = Image.open(ra).convert('RGB').resize((SO * O, SO * O), Image.LANCZOS); a = np.asarray(im, np.float32)
    al, k = hr.tach_nen(a, giu_nho=0.0015); col = hr.khu_xanh(a, al, k)
    lab, nl = ndi.label(ndi.binary_dilation(al > 0.3, iterations=4))
    for i, x in enumerate(nhom):
        cx0, cy0 = (i % SO) * O, (i // SO) * O; mk = np.zeros(lab.shape, bool)
        for j in range(1, nl + 1):                     # gom MỌI mảnh có tâm trong ô (gác lơ lửng, mây… tách rời thân chính)
            ys, xs = np.nonzero(lab == j)
            if len(xs) < 150: continue
            if cx0 <= xs.mean() < cx0 + O and cy0 <= ys.mean() < cy0 + O: mk |= lab == j
        if not mk.any(): print('  thiếu quân ô', i + 1, x['id'], x['t'], flush=True); continue
        ys, xs = np.nonzero(mk); y0, y1, x0, x1 = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1
        rgba = np.dstack([col, al * 255 * mk])[y0:y1, x0:x1].astype(np.uint8)
        Image.fromarray(rgba).save(od + f"{x['id']}.png")

# ---------- ghép ----------
def ghep(q, kieu, S=2.5):
    D = json.load(open(f'work/quan-co/q{q}/dat.json', encoding='utf-8')); od = f'work/quan-co/q{q}/{kieu}/'
    x0, y0, x1, y1 = khung(q); G = Image.open(GOC).convert('RGB'); gw, gh = G.size
    nen = G.crop((int(x0 * gw / WW), int(y0 * gh / WH), int(x1 * gw / WW), int(y1 * gh / WH))).resize((int((x1 - x0) * S), int((y1 - y0) * S)), Image.LANCZOS).convert('RGBA')
    for x in sorted(D, key=lambda d: d['y']):          # xa trước, gần sau
        f = od + f"{x['id']}.png"
        if not os.path.exists(f): continue
        h = Image.open(f); w = int(x['w'] * S); h = h.resize((w, int(w * h.height / h.width)), Image.LANCZOS)
        px, py = int((x['x'] - x0) * S - w / 2), int((x['y'] - y0) * S - h.height)
        # bóng đổ SÁT quân (người dùng 2026-11-29: bóng cũ cách xa, trông như lơ lửng): lấy chính hình bóng quân, lệch rất ít xuống-phải
        # (ánh sáng từ trên-trái), mờ nhẹ; thêm vệt tối mỏng ngay dưới mép bệ để quân 'chạm' giấy
        A_ = np.asarray(h)[..., 3].astype(np.float32) / 255; sh = Image.new('RGBA', nen.size, (0, 0, 0, 0))
        bong = Image.fromarray((A_ * 120).astype(np.uint8)); dx, dy = max(1, int(w * 0.015)), max(1, int(w * 0.012))
        sh.paste(Image.new('RGBA', h.size, (35, 22, 10, 255)), (px + dx, py + dy), bong)
        ys = np.nonzero(A_.max(1) > 0.5)[0]; yb = py + (ys.max() if len(ys) else h.height)
        ImageDraw.Draw(sh).ellipse((px + w * 0.1, yb - w * 0.025, px + w * 0.92, yb + w * 0.02), fill=(30, 18, 8, 90))
        nen = Image.alpha_composite(nen, sh.filter(ImageFilter.GaussianBlur(max(1.2, w * 0.012))))
        l = Image.new('RGBA', nen.size, (0, 0, 0, 0)); l.paste(h, (px, py)); nen = Image.alpha_composite(nen, l)
    nen.convert('RGB').save(f'work/quan-co/q{q}/ghep-{kieu}.jpg', quality=90); print('ghép', kieu, nen.size, flush=True)

def _main_cu():
    if A[0] == 'dat':
        D = dat(int(A[1])); print(len(D), 'nơi;', sum(1 for d in D if d['loi']), 'còn lỗi:', [(d['id'], d['t'], d['loi']) for d in D if d['loi']], flush=True)
    elif A[0] == 've': ve(int(A[1]), A[2])
    elif A[0] == 'ghep': ghep(int(A[1]), A[2])


# ======================= Phương án KHỐI ĐẤT LỤC GIÁC (2026-11-29) =======================
#   1) de    : vẽ một loạt khối đất mỏng hình lục giác trống (không công trình), cạnh trước song song đáy ảnh
#   2) chon  : chấm từng khối theo độ khớp với lục giác đều đỉnh nhọn trên/dưới (đúng hình ô lưới game), lấy khối tốt nhất
#   3) ve2   : đặt ĐÚNG khối đó vào mỗi ô của bảng 3×3, Qwen vẽ công trình lên trên (giữ nguyên khối) -> mọi quân chung một lớp đất
#   4) ghep2 : mỗi nơi là một lục giác lớn 1/7/19/37 ô (lg.json, theo lgCo/hinhLG của game); co giãn quân để khối đất trùm đúng lục giác đó
#   python tools/quan-co.py de|chon            ;  python tools/quan-co.py ve2|ghep2 <quận> <muc|mau>
NO_XANH = ("The model itself contains NO green color at all: trees, foliage, roofs, grass and everything on it are painted only in browns, ochres, "
           "warm greys and very dark olive-brown. Pure green is used ONLY for the flat background.")
DE_DIR = 'work/quan-co/de/'
def luc_giac(cx, cy, w, h=None):        # lục giác ĐỈNH NHỌN TRÊN / DƯỚI, hai cạnh trái phải thẳng đứng (đúng ô lưới game), rộng w (cạnh-cạnh), cao h (đỉnh-đỉnh)
    h = h or w * 1.1547
    return [(cx, cy - h / 2), (cx + w / 2, cy - h / 4), (cx + w / 2, cy + h / 4), (cx, cy + h / 2), (cx - w / 2, cy + h / 4), (cx - w / 2, cy - h / 4)]

def de():
    m = nap('m', 'tools/quan-ve.py'); lo = nap('lo', 'tools/quan-ve-lo.py'); os.makedirs(DE_DIR, exist_ok=True)
    REF = ('work/quan-5/ref-phong.png' if __import__('os').path.exists('work/quan-5/ref-phong.png') else 'src/assets-goc/dia-diem-roi/mau/ref-phong.webp'); lo.up(REF)
    for b, seed in ((0, 303), (1, 404)):
        bg = Image.new('RGB', (SO * O, SO * O), (0, 255, 0)); d = ImageDraw.Draw(bg)
        for i in range(9):
            cx, cy = (i % SO) * O + O / 2, (i // SO) * O + O / 2; d.polygon(luc_giac(cx, cy, O * 0.68), outline=(0, 200, 0), width=3)
        lay = DE_DIR + f'luoi-{b}.png'; bg.save(lay); lo.up(lay)
        P = ("Image 1 is a green sheet with nine faint hexagon outlines in a 3 by 3 grid. Image 2 is an antique Chinese fantasy map (style and color reference only). "
             "In each of the nine cells draw ONE EMPTY thin hexagonal slab of packed earth, exactly filling the hexagon outline of its cell: a regular hexagon with one pointed corner at the TOP and one pointed corner at the BOTTOM "
             "and two straight VERTICAL sides on the left and on the right (like a pointy-top hex tile of a board game), seen from high above so the top face keeps almost its true regular hexagon shape, "
             "the front edges showing a very thin layer of soil and stone only about 2 millimetres thick. The slabs are completely EMPTY and flat: no buildings, no trees, no rocks, "
             "no grass, no objects at all, just bare packed earth in warm ochre and sepia like image 2, with subtle texture. " + NO_XANH +
             " Background: flat solid pure chroma-key green (#00FF00); no outlines drawn, no text.")
        ra = DE_DIR + f'bang-{b}.png'
        if not os.path.exists(ra): lo.chay(m.wf(os.path.basename(lay), P, seed, f'de-{b}', img2=os.path.basename(REF), res=SO * O), ra)
        print('bảng đất', b, 'xong', flush=True)

def iou_lg(mk):
    """Độ khớp của hình khối với lục giác đều đỉnh nhọn trên/dưới như ô lưới game (cùng bề rộng, căn trên)."""
    ys, xs = np.nonzero(mk); x0, x1, y0, y1 = xs.min(), xs.max() + 1, ys.min(), ys.max() + 1; w = x1 - x0
    lg = Image.new('L', mk.shape[::-1], 0); ImageDraw.Draw(lg).polygon(luc_giac((x0 + x1) / 2, y0 + w * 0.5774, w), fill=255); lg = np.asarray(lg) > 0
    return float((mk & lg).sum() / max((mk | lg).sum(), 1))

def chon():
    kq = []
    for b in (0, 1):
        im = Image.open(DE_DIR + f'bang-{b}.png').convert('RGB').resize((SO * O, SO * O), Image.LANCZOS); a = np.asarray(im, np.float32)
        al, k = hr.tach_nen(a, giu_nho=0.003); col = hr.khu_xanh(a, al, k)
        for i in range(9):
            X, Y = (i % SO) * O, (i // SO) * O; sub = al[Y:Y + O, X:X + O] > 0.5
            if sub.sum() < 2000: continue
            lab, n = ndi.label(sub); j = 1 + int(np.argmax(ndi.sum(sub, lab, range(1, n + 1)))); mk = ndi.binary_fill_holes(lab == j)
            s = iou_lg(mk); ys, xs = np.nonzero(mk)
            rgba = np.dstack([col[Y:Y + O, X:X + O], al[Y:Y + O, X:X + O] * 255 * mk])[ys.min():ys.max() + 1, xs.min():xs.max() + 1].astype(np.uint8)
            f = DE_DIR + f'de-{b}-{i}.png'; Image.fromarray(rgba).save(f); kq.append((s, f))
    kq.sort(reverse=True); print('khớp nhất:', [(round(s, 3), os.path.basename(f)) for s, f in kq[:5]], flush=True)
    Image.open(kq[0][1]).save(DE_DIR + 'chon.png')
    C = 200; out = Image.new('RGB', (len(kq) * C, C + 24), (24, 24, 28)); dr = ImageDraw.Draw(out)
    for i, (s, f) in enumerate(kq):
        t = Image.open(f); t.thumbnail((C - 10, C - 10)); out.paste(t, (i * C + 5, 24), t); dr.text((i * C + 6, 4), f'{s:.3f}' + (' CHON' if i == 0 else ''), fill='white')
    out.save(DE_DIR + 'cham.jpg', quality=88)

SLAB_W = 0.62   # bề ngang khối đất trong ô bảng (phần của O)
def ve2(q, kieu):
    m = nap('m', 'tools/quan-ve.py'); lo = nap('lo', 'tools/quan-ve-lo.py')
    L = [n for n in json.load(open(f'work/quan-co/q{q}/lg.json'))['noi'] if 'R' in n]; od = f'work/quan-co/q{q}/lg-{kieu}/'; os.makedirs(od, exist_ok=True)
    de_ = Image.open(DE_DIR + 'chon.png'); sw = int(O * SLAB_W); de_ = de_.resize((sw, int(sw * de_.height / de_.width)), Image.LANCZOS)
    REF = ('work/quan-5/ref-phong.png' if __import__('os').path.exists('work/quan-5/ref-phong.png') else 'src/assets-goc/dia-diem-roi/mau/ref-phong.webp'); lo.up(REF); vi = {}
    for b in range(0, len(L), 9):
        nhom = L[b:b + 9]; bg = Image.new('RGB', (SO * O, SO * O), (0, 255, 0))
        for i, x in enumerate(nhom):
            px, py = (i % SO) * O + (O - sw) // 2, (i // SO) * O + int(O * 0.95) - de_.height; bg.paste(de_, (px, py), de_)
            vi[x['id']] = (b // 9, i, px, py, sw, de_.height)   # vị trí khối đất trong bảng (để căn lục giác khi ghép)
        lay = od + f'luoi-{b // 9}.png'; bg.save(lay); lo.up(lay)
        ds = ' '.join(f"Cell {i + 1} ({['top', 'middle', 'bottom'][i // SO]} row, {['left', 'center', 'right'][i % SO]}): {MO.get(x['t'], MO['phe'])}. {quy(x['t'])[0]}." for i, x in enumerate(nhom))
        P = (f"Image 1 is a green sheet with {len(nhom)} identical thin hexagonal earth slabs in a 3 by 3 grid. Image 2 is an antique Chinese fantasy world map (style reference). "
             "On top of EACH slab build one small handcrafted tabletop miniature, so every place stands on that same slab. KEEP EVERY SLAB EXACTLY AS IT IS: same hexagon shape, size, "
             "position and thin edge; do not redraw, enlarge, rotate or cover the slab's outline; all buildings stay inside the hexagon top surface. "
             f"{CAM} {KIEU[kieu]} {NO_XANH} {ds} "
             "Empty cells stay plain green. Background: flat solid pure chroma-key green (#00FF00) around and between the pieces; no grid lines, no text.")
        ra = od + f'bang-{b // 9}.png'
        if not os.path.exists(ra) or os.environ.get('VE_LAI'): lo.chay(m.wf(os.path.basename(lay), P, int(os.environ.get('SEED', 37)) + b, f'lg{q}-{kieu}-{b // 9}', img2=os.path.basename(REF), res=SO * O), ra)
        cat2(ra, nhom, od, vi); print(kieu, 'bảng', b // 9, 'xong', flush=True)

def cat2(ra, nhom, od, vi):
    im = Image.open(ra).convert('RGB').resize((SO * O, SO * O), Image.LANCZOS); a = np.asarray(im, np.float32)
    al, k = hr.tach_nen(a, giu_nho=0.0015); col = hr.khu_xanh(a, al, k)
    lab, nl = ndi.label(ndi.binary_dilation(al > 0.3, iterations=4)); meta = {}
    for i, x in enumerate(nhom):
        cx0, cy0 = (i % SO) * O, (i // SO) * O; mk = np.zeros(lab.shape, bool)
        for j in range(1, nl + 1):
            ys, xs = np.nonzero(lab == j)
            if len(xs) < 150: continue
            if cx0 <= xs.mean() < cx0 + O and cy0 <= ys.mean() < cy0 + O: mk |= lab == j
        if not mk.any(): print('  thiếu quân ô', i + 1, x['id'], flush=True); continue
        ys, xs = np.nonzero(mk); y0, y1, x0, x1 = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1
        Image.fromarray(np.dstack([col, al * 255 * mk])[y0:y1, x0:x1].astype(np.uint8)).save(od + f"{x['id']}.png")
        _, _, px, py, sw, sh = vi[x['id']]; meta[x['id']] = {'sx': int(px - x0), 'sy': int(py - y0), 'sw': sw, 'sh': sh}   # khối đất trong ảnh quân
    f = od + 'khoi.json'; M = json.load(open(f)) if os.path.exists(f) else {}; M.update({str(k): v for k, v in meta.items()}); json.dump(M, open(f, 'w'))

def ghep2(q, kieu, S=2.5, luoi=False):
    J = json.load(open(f'work/quan-co/q{q}/lg.json')); L = [n for n in J['noi'] if 'R' in n]; od = f'work/quan-co/q{q}/lg-{kieu}/'; M = json.load(open(od + 'khoi.json'))
    x0, y0, x1, y1 = khung(q); G = Image.open(GOC).convert('RGB'); gw, gh = G.size
    nen = G.crop((int(x0 * gw / WW), int(y0 * gh / WH), int(x1 * gw / WW), int(y1 * gh / WH))).resize((int((x1 - x0) * S), int((y1 - y0) * S)), Image.LANCZOS).convert('RGBA')
    if luoi:   # vẽ các ô của từng lục giác lớn để soát độ khớp
        l = Image.new('RGBA', nen.size, (0, 0, 0, 0)); d = ImageDraw.Draw(l); R0 = 30 / math.sqrt(3)
        for n in L:
            for cx, cy in n['o']:
                d.polygon([((cx - x0 + R0 * math.cos(math.radians(30 + 60 * k))) * S, (cy - y0 + R0 * math.sin(math.radians(30 + 60 * k))) * S) for k in range(6)], outline=(160, 20, 20, 160))
        nen = Image.alpha_composite(nen, l)
    for n in sorted(L, key=lambda n: n['y']):
        f = od + f"{n['id']}.png"
        if not os.path.exists(f): continue
        h = Image.open(f); m_ = dict(M[str(n['id'])])
        # đo khối đất trên chính quân (Qwen có thể xê dịch khối chút ít): mép dưới cùng + hàng rộng nhất ở phần dưới
        A0 = np.asarray(h)[..., 3] > 128; rows = np.nonzero(A0.any(1))[0]; yb = rows.max(); rt = m_['sh'] / m_['sw']
        lo_ = [y for y in rows if y >= yb - 0.9 * rt * A0.shape[1]]
        rw = {y: (np.nonzero(A0[y])[0].min(), np.nonzero(A0[y])[0].max()) for y in lo_}; yw = max(rw, key=lambda y: rw[y][1] - rw[y][0])
        sw_ = rw[yw][1] - rw[yw][0] + 1; m_.update(sw=sw_, sh=sw_ * rt, sx=rw[yw][0], sy=yb + 1 - sw_ * rt)
        # cỡ cụm ô thật: rộng (2R+1) ô, cao 2R hàng + một ô (ô đỉnh nhọn trên/dưới); một ô lẻ thì lấy trung bình hai chiều
        Wt = (2 * n['R'] + 1) * 30 * S; Ht = (2 * n['R'] * 30 * 0.866 + 34.64) * S   # ô lẻ: đúng 30 × 34,6 như ô lưới
        kx = Wt / m_['sw']; ky = Ht / (m_['sh'] * 0.94)                 # mặt trên khối ~94% chiều cao khối (phần còn lại là mép dày)
        ky = min(max(ky, kx * 0.9), kx * 1.15)                          # chỉ nắn dọc tối đa ±15% để công trình không méo
        h = h.resize((max(1, int(h.width * kx)), max(1, int(h.height * ky))), Image.LANCZOS); w = h.width
        # tâm mặt trên khối đất (bỏ phần mép dày ở dưới) trùng tâm lục giác lớn
        tx, ty = (m_['sx'] + m_['sw'] / 2) * kx, (m_['sy'] + m_['sh'] * 0.47) * ky
        px, py = int((n['x'] - x0) * S - tx), int((n['y'] - y0) * S - ty)
        A_ = np.asarray(h)[..., 3].astype(np.float32) / 255; sh = Image.new('RGBA', nen.size, (0, 0, 0, 0))
        sh.paste(Image.new('RGBA', h.size, (35, 22, 10, 255)), (px + max(1, int(w * 0.012)), py + max(1, int(w * 0.01))), Image.fromarray((A_ * 120).astype(np.uint8)))
        nen = Image.alpha_composite(nen, sh.filter(ImageFilter.GaussianBlur(max(1.2, w * 0.01))))
        l = Image.new('RGBA', nen.size, (0, 0, 0, 0)); l.paste(h, (px, py)); nen = Image.alpha_composite(nen, l)
    ten = f'work/quan-co/q{q}/ghep2-{kieu}' + ('-luoi' if luoi else '') + '.jpg'; nen.convert('RGB').save(ten, quality=90); print('ghép', ten, flush=True)

if __name__ == '__main__' and A:
    _main_cu()
    if A[0] == 'de': de()
    elif A[0] == 'chon': chon()
    elif A[0] == 've2': ve2(int(A[1]), A[2])
    elif A[0] == 'ghep2': ghep2(int(A[1]), A[2]); ghep2(int(A[1]), A[2], luoi=True)
