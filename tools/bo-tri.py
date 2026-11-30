# Bố trí lại địa điểm cả bản đồ theo mặt nạ trắng đen (work/tien-canh/mask-tt.png: trắng = núi / cây nhô lên) — 2026-11-29.
#   - Nhà dân, thôn, trấn, thành, chợ…: chỉ trên vùng ĐEN (đất bằng), không đè cây, không trên nước.
#   - Hang động, bí cảnh, di tích, mỏ, mộ cổ, yêu sào…: được nằm trên sườn núi (vùng trắng), không trên nước.
#   - Tông môn: trên ĐỈNH các khối núi lớn.  - Nơi thiên nhiên (núi, rừng, hoang, sông, biển, đầm, thiên): giữ chỗ cũ.
#   - Giảm số thành trấn (GIAM), giữ tỉ lệ theo từng đại khu vực; khoảng cách tối thiểu giữa thành trấn và giữa tông môn (CACH).
#   python tools/bo-tri.py          -> work/bo-tri/plan.json, xem.jpg (dấu màu theo loại), bao-cao.txt
#   (cần work/bo-tri/luoi.json: ô lưới + nơi hiện tại, xuất từ game bằng tools/run.js)
import json, math, random, os
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as ndi
Image.MAX_IMAGE_PIXELS = None
WW, WH = 3556, 2000; S = 1.0                      # làm việc ở 1 điểm ảnh / đơn vị thế giới
J = json.load(open('work/bo-tri/luoi.json' if os.path.exists('work/bo-tri/luoi.json') else 'src/assets-goc/dia-diem-roi/du-lieu/bo-tri-luoi.json'))
os.makedirs('work/bo-tri', exist_ok=True); C = J['C']; N = J['N']
tt = np.asarray(Image.open('work/tien-canh/mask-tt.png' if os.path.exists('work/tien-canh/mask-tt.png') else 'src/assets-goc/dia-diem-roi/du-lieu/mask-tt.webp').convert('L').resize((WW, WH), Image.BILINEAR)) > 127
G = Image.open('src/assets-goc/ban-do/Hidden-map - Backup.webp').convert('RGB').resize((WW, WH), Image.LANCZOS); g = np.asarray(G, np.float32)
nuoc = ndi.binary_opening((g[..., 2] - g[..., 0] > -12) & (g.mean(2) > 120) & ~tt, iterations=2)
# đỉnh núi: khối trắng lớn; điểm thuộc 30% trên cùng của khối theo từng cột
lab, nl = ndi.label(tt); sz = ndi.sum(tt, lab, range(1, nl + 1)); LON = 1 + np.where(sz > 9000)[0]
dinh = np.zeros_like(tt)
for j in LON:
    ys, xs = np.nonzero(lab == j)
    if len(xs) == 0: continue
    y0 = ys.min(); h = ys.max() - y0
    dinh |= (lab == j) & (np.arange(WH)[:, None] < y0 + h * 0.45)
quanh = ndi.uniform_filter(tt.astype(np.float32), size=300)   # mật độ địa hình trong ~150 đơn vị quanh mỗi điểm
DAN = {'thanh', 'tuthanh', 'tran', 'tutran', 'cho', 'ancu', 'duoc'}
SUON = {'dong', 'dongthien', 'bicanh', 'ditich', 'khoang', 'como', 'yeusao', 'sao', 'linhdia', 'ma', 'phe'}
THIEN = {'nui', 'rung', 'hoang', 'song', 'bien', 'dam', 'thien'}
GIAM = {'thanh': 20, 'tuthanh': 16, 'tran': 48, 'tutran': 26, 'cho': 8}
BK = {'tong': 55, 'thanh': 42, 'tuthanh': 38, 'tran': 22, 'tutran': 26, 'cho': 20}      # bán kính chỗ đứng (đơn vị)
CACH = {('tong', 'tong'): 280, ('thanh', 'thanh'): 260, ('thanh', 'tuthanh'): 220, ('tuthanh', 'tuthanh'): 220,
        ('thanh', 'tran'): 130, ('thanh', 'tutran'): 130, ('tuthanh', 'tran'): 120, ('tuthanh', 'tutran'): 120,
        ('tran', 'tran'): 120, ('tran', 'tutran'): 110, ('tutran', 'tutran'): 120, ('cho', 'cho'): 150}
def cach(a, b): return CACH.get((a, b)) or CACH.get((b, a)) or 60

def ty_le(m, x, y, r):
    x0, x1, y0, y1 = int(max(0, x - r)), int(min(WW, x + r)), int(max(0, y - r * 0.7)), int(min(WH, y + r * 0.5))
    return float(m[y0:y1, x0:x1].mean()) if x1 > x0 and y1 > y0 else 1.0

rnd = random.Random(7)
# hạn mức theo đại khu vực (giữ tỉ lệ cũ)
dem = {}
for n in N: dem.setdefault(n['t'], {}).setdefault(n['reg'], 0); dem[n['t']][n['reg']] += 1
def han_muc(t):
    d = dem.get(t, {}); tong_ = sum(d.values()); muon = GIAM.get(t, tong_)
    hm = {r: int(round(v * muon / max(tong_, 1))) for r, v in d.items()}
    while sum(hm.values()) > muon: hm[max(hm, key=hm.get)] -= 1
    while sum(hm.values()) < muon: hm[max(d, key=lambda r: d[r] - hm[r])] += 1
    return hm
O = [c for c in C if c[2] is not None and c[2] >= 0]
da = []   # (t, x, y, id)
for n in N:
    if n['t'] in THIEN: da.append((n['t'], n['x'], n['y'], n['id']))
bc = []; out = [{'id': n['id'], 't': n['t'], 'x': n['x'], 'y': n['y'], 'giu': True} for n in N if n['t'] in THIEN]

def chon(t, reg, ids):
    """Chọn chỗ cho một nơi loại t trong đại khu vực reg."""
    r = BK.get(t, 16); best = None
    cand = [c for c in O if c[2] == reg]; rnd.shuffle(cand)
    for x, y, rg, ds, ter in cand[:2200]:
        if not (110 < x < WW - 110 and 130 < y < WH - 140): continue          # trong khung bản đồ
        if quanh[int(y), int(x)] < 0.06: continue                              # giữa giấy trống (không cây núi gì quanh) -> không phải đất liền
        if ty_le(nuoc, x, y, r) > 0.02: continue
        tr = ty_le(tt, x, y, r)
        if t == 'tong':
            if ty_le(dinh, x, y, r * 0.6) < 0.6: continue
            diem = 0
        elif t in DAN:
            if tr > 0.04: continue                       # không đè cây / núi
            diem = tr * 10
        elif t in SUON:
            diem = abs(tr - 0.5) * 2                     # thích sườn núi / mép rừng
        else:
            if tr > 0.3: continue
            diem = tr
        ok = True; gan = 1e9
        for t2, x2, y2, _ in da:
            d = math.hypot(x - x2, y - y2)
            if d < cach(t, t2): ok = False; break
            if t2 == t: gan = min(gan, d)
        if not ok: continue
        diem -= min(gan, 600) / 600                      # rải đều: xa nơi cùng loại
        if best is None or diem < best[0]: best = (diem, x, y)
    return best

THU_TU = ['tong', 'thanh', 'tuthanh', 'tutran', 'tran', 'cho', 'ancu', 'duoc', 'khoang', 'linhdia', 'dong', 'dongthien', 'bicanh', 'ditich', 'como', 'yeusao', 'sao', 'phe', 'ma']
for t in THU_TU:
    hm = han_muc(t); ids = [n['id'] for n in N if n['t'] == t]
    for reg, k in sorted(hm.items()):
        cu = [n['id'] for n in N if n['t'] == t and n['reg'] == reg]
        for i in range(k):
            b = chon(t, reg, ids)
            if not b: bc.append(f'{t} khu {reg}: hết chỗ hợp lệ ({i}/{k})'); break
            nid = cu[i] if i < len(cu) else None
            da.append((t, b[1], b[2], nid)); out.append({'id': nid, 't': t, 'x': b[1], 'y': b[2], 'reg': reg})
bo = [n['id'] for n in N if n['t'] not in THIEN and n['id'] not in {o['id'] for o in out}]
json.dump({'noi': out, 'bo': bo}, open('work/bo-tri/plan.json', 'w'))
# soát: vi phạm khoảng cách, đè cây, trên nước
vp = []
for i, a in enumerate(out):
    for b in out[i + 1:]:
        if a.get('giu') or b.get('giu'): continue
        if math.hypot(a['x'] - b['x'], a['y'] - b['y']) < cach(a['t'], b['t']) - 1: vp.append((a['t'], b['t']))
    if not a.get('giu') and a['t'] in DAN and ty_le(tt, a['x'], a['y'], BK.get(a['t'], 16)) > 0.04: vp.append(('đè cây', a['t']))
from collections import Counter
cu = Counter(n['t'] for n in N); moi = Counter(o['t'] for o in out)
L = [f"{t}: {cu[t]} -> {moi.get(t, 0)}" for t in sorted(cu)]
txt = 'Số nơi: %d -> %d\n' % (len(N), len(out)) + '\n'.join(L) + '\nVi phạm: %d\n' % len(vp) + '\n'.join(bc)
open('work/bo-tri/bao-cao.txt', 'w', encoding='utf-8').write(txt); print(txt)
# xem: bản đồ + mặt nạ mờ + dấu màu theo loại
MAU = {'tong': (200, 30, 30), 'thanh': (30, 60, 200), 'tuthanh': (110, 40, 190), 'tran': (20, 140, 60), 'tutran': (0, 160, 160), 'cho': (230, 140, 0)}
im = G.copy().convert('RGBA'); ov = Image.new('RGBA', im.size, (0, 0, 0, 0)); m_ = Image.fromarray((tt * 60).astype(np.uint8))
ov.paste(Image.new('RGBA', im.size, (255, 255, 255, 255)), (0, 0), m_); im = Image.alpha_composite(im, ov); d = ImageDraw.Draw(im)
for o in out:
    c = MAU.get(o['t'], (90, 70, 50) if not o.get('giu') else (150, 150, 150)); r = BK.get(o['t'], 10) * (0.8 if o['t'] in MAU else 0.6)
    d.ellipse((o['x'] - r, o['y'] - r, o['x'] + r, o['y'] + r), outline=c + (255,), width=4 if o['t'] in MAU else 2)
y = 10
for k, c in MAU.items(): d.rectangle((10, y, 34, y + 18), fill=c); d.text((40, y + 2), k, fill=(0, 0, 0)); y += 24
im.convert('RGB').save('work/bo-tri/xem.jpg', quality=85)
