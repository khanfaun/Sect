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
       "the front of every model faces the viewer straight on, its front edge parallel to the bottom of the image; NO isometric diagonal rotation, NO side view, NO top-down view; "
       "light falls from the upper left.")
BE = ("Each place is a small handcrafted TABLETOP MINIATURE / game piece standing on its own thin base: an irregular flat slab of packed earth and stone, "
      "about as thick as a coin, whose front edge shows a thin layer of soil and rock. Everything of the place sits on top of the base; nothing hangs outside it.")
KIEU = {
  'muc': "Style: exactly like image 2, an antique hand-painted Chinese fantasy map: brown-black ink outlines with ink-wash shading and soft sepia, ochre and muted olive colors.",
  'mau': ("Style: NO ink outlines and NO line art at all; soft painterly color modelling with gentle light and shadow, like a hand-painted miniature, "
          "but using exactly the color palette, tone and mood of image 2: warm sepia, ochre, faded olive green, grey-blue roofs, aged paper warmth, low saturation."),
}
MO = {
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
    tt = np.asarray(Image.open('work/tien-canh/mask-tt.png').convert('L')) > 127           # vật nhô (núi, cây, đá)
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
    D = json.load(open(f'work/quan-co/q{q}/dat.json', encoding='utf-8'))
    x0 = min(d['x'] - d['w'] for d in D); x1 = max(d['x'] + d['w'] for d in D); y0 = min(d['y'] - d['w'] * 1.2 for d in D); y1 = max(d['y'] + d['w'] * 0.4 for d in D)
    return max(0, x0), max(0, y0), min(WW, x1), min(WH, y1)

# ---------- vẽ 9 quân / ảnh ----------
SO = 3; O = 448     # lưới 3×3, mỗi ô 448 -> ảnh 1344
def ve(q, kieu):
    m = nap('m', 'tools/quan-ve.py'); lo = nap('lo', 'tools/quan-ve-lo.py')
    D = json.load(open(f'work/quan-co/q{q}/dat.json', encoding='utf-8')); od = f'work/quan-co/q{q}/{kieu}/'; os.makedirs(od, exist_ok=True)
    REF = 'work/quan-5/ref-phong.png'; lo.up(REF)
    for b in range(0, len(D), SO * SO):
        nhom = D[b:b + SO * SO]
        # ảnh 1 = tờ xanh có lưới 3×3 + elip mờ đánh dấu chỗ bệ (to nhỏ theo cỡ quân) -> Qwen giữ đúng thứ tự, đúng ô
        bg = Image.new('RGB', (SO * O, SO * O), (0, 255, 0)); d = ImageDraw.Draw(bg); wmax = max(x['w'] for x in nhom)
        for i, x in enumerate(nhom):
            cx, cy = (i % SO) * O + O / 2, (i // SO) * O + O * 0.72; rw = O * 0.42 * (0.55 + 0.45 * x['w'] / wmax)
            d.ellipse((cx - rw, cy - rw * 0.24, cx + rw, cy + rw * 0.24), fill=(0, 225, 0))
        lay = od + f'luoi-{b // 9}.png'; bg.save(lay); lo.up(lay)
        BT = ['', ' Make it clearly different from the other pieces of the same kind: different layout and shape of the base.', ' Another distinct variation: asymmetric layout, different roof heights.']
        dem = {}; bt = []
        for x in nhom: dem[x['t']] = dem.get(x['t'], -1) + 1; bt.append(BT[min(dem[x['t']], 2)])
        ds = ' '.join(f"Cell {i + 1} ({['top', 'middle', 'bottom'][i // SO]} row, {['left', 'center', 'right'][i % SO]}): {MO.get(x['t'], MO['phe'])}"
                      + (" — large and grand" if x['w'] > 150 else " — small and modest" if x['w'] < 70 else "") + '.' + bt[i] for i, x in enumerate(nhom))
        P = (f"Image 1 is a green sheet divided into a 3 by 3 grid of cells with a faint oval in each used cell. Image 2 is a sample of an antique Chinese fantasy world map (style reference only). "
             f"Draw {len(nhom)} SEPARATE miniature pieces, exactly one centered in each cell, each standing on the oval of its cell, clearly apart from each other with plain green between them; "
             f"cells without an oval stay empty green. {BE} {CAM} {KIEU[kieu]} {ds} "
             "Background: flat solid pure chroma-key green (#00FF00) everywhere around and between the pieces; no grid lines drawn, no text, no shadows on the background.")
        ra = od + f'bang-{b // 9}.png'
        if not os.path.exists(ra): lo.chay(m.wf(os.path.basename(lay), P, int(os.environ.get('SEED', 17)) + b, f'qc{q}-{kieu}-{b // 9}', img2=os.path.basename(REF), res=SO * O), ra)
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
        # bóng đổ tiếp đất mềm dưới bệ (như quân cờ đặt lên giấy)
        bo = Image.new('RGBA', nen.size, (0, 0, 0, 0)); ImageDraw.Draw(bo).ellipse((px + w * 0.08, py + h.height - w * 0.12, px + w * 0.98, py + h.height + w * 0.05), fill=(40, 25, 10, 110))
        nen = Image.alpha_composite(nen, bo.filter(ImageFilter.GaussianBlur(w * 0.04)))
        l = Image.new('RGBA', nen.size, (0, 0, 0, 0)); l.paste(h, (px, py)); nen = Image.alpha_composite(nen, l)
    nen.convert('RGB').save(f'work/quan-co/q{q}/ghep-{kieu}.jpg', quality=90); print('ghép', kieu, nen.size, flush=True)

if __name__ == '__main__':
    if A[0] == 'dat':
        D = dat(int(A[1])); print(len(D), 'nơi;', sum(1 for d in D if d['loi']), 'còn lỗi:', [(d['id'], d['t'], d['loi']) for d in D if d['loi']], flush=True)
    elif A[0] == 've': ve(int(A[1]), A[2])
    elif A[0] == 'ghep': ghep(int(A[1]), A[2])
