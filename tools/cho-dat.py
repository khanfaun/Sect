# Phân loại từng ô lục giác theo ảnh bản đồ đã mở (Hidden-map - Backup) + mặt nạ trắng đen (trắng = núi / cây nhô lên)
# để luật đặt nơi ngẫu nhiên (core2/93) biết loại nơi nào được đứng ở đâu (người dùng 2026-11-29).
#   d = đỉnh khối núi lớn (tông môn)        r = đất bằng RỘNG, thoáng (tông môn / thành lớn)
#   b = đất bằng (thành, trấn, chợ…)         s = sườn núi / mép rừng (hang động, bí cảnh, di tích…)
#   k = núi / rừng dày (nơi hoang dã)        n = mặt nước (sông, hồ, biển: bí cảnh dưới nước, thuỷ phủ)
#   0 = không dùng (ngoài bản đồ, giấy trống ngoài mép)
#   python tools/cho-dat.py   -> src/game/core2/03f-cho-dat.js (CHO_DAT: chuỗi, mỗi ký tự một ô)
import json, os
import numpy as np
from PIL import Image
from scipy import ndimage as ndi
Image.MAX_IMAGE_PIXELS = None
WW, WH = 3556, 2000
J = json.load(open('work/bo-tri/luoi.json' if os.path.exists('work/bo-tri/luoi.json') else 'src/assets-goc/dia-diem-roi/du-lieu/bo-tri-luoi.json'))
C = J['C']
tt = np.asarray(Image.open('src/assets-goc/dia-diem-roi/du-lieu/mask-tt.webp').convert('L').resize((WW, WH), Image.BILINEAR)) > 127
g = np.asarray(Image.open('src/assets-goc/ban-do/Hidden-map - Backup.webp').convert('RGB').resize((WW, WH), Image.LANCZOS), np.float32)
nuoc = ndi.binary_opening((g[..., 2] - g[..., 0] > -12) & (g.mean(2) > 120) & ~tt, iterations=2)
lab, nl = ndi.label(tt); sz = ndi.sum(tt, lab, range(1, nl + 1)); LON = 1 + np.where(sz > 9000)[0]
dinh = np.zeros_like(tt)
for j in LON:
    m = lab == j; ys = np.nonzero(m.any(1))[0]; y0, h = ys.min(), ys.max() - ys.min()
    dinh |= m & (np.arange(WH)[:, None] < y0 + h * 0.45)
quanh = ndi.uniform_filter(tt.astype(np.float32), size=300)
def tl(m, x, y, r):
    x0, x1, y0, y1 = int(max(0, x - r)), int(min(WW, x + r)), int(max(0, y - r * 0.7)), int(min(WH, y + r * 0.5))
    return float(m[y0:y1, x0:x1].mean()) if x1 > x0 and y1 > y0 else 1.0
out = []
from collections import Counter
for x, y, rg, ds, ter in C:
    if rg is None or rg < 0 or not (60 < x < WW - 60 and 70 < y < WH - 80) or quanh[int(y), int(x)] < 0.04: out.append('0'); continue
    w = tl(nuoc, x, y, 14); t = tl(tt, x, y, 16)
    if w > 0.5: out.append('n'); continue
    if w > 0.05: out.append('k' if t > 0.3 else 'b' if t < 0.05 else 's'); continue   # bờ nước: không cho thành trấn (b ở bờ vẫn để, luật thành trấn còn soát nước)
    if tl(dinh, x, y, 30) > 0.6: out.append('d'); continue
    if t < 0.04: out.append('r' if tl(tt, x, y, 60) < 0.05 and tl(nuoc, x, y, 60) < 0.01 else 'b'); continue
    out.append('s' if t < 0.7 else 'k')
s = ''.join(out); print(Counter(s))
open('src/game/core2/03f-cho-dat.js', 'w', encoding='utf-8').write(
  '// Sinh bằng tools/cho-dat.py — loại chỗ đứng của từng ô (d đỉnh núi, r đất rộng, b đất bằng, s sườn, k núi rừng dày, n nước, 0 không dùng)\nconst CHO_DAT="' + s + '";\n')
