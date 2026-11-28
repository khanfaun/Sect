# Gộp bản đồ đã khám phá thành MỘT ảnh lớn duy nhất (2026-11-29, thay cho ô ảnh O_ANH):
#   ảnh nền gốc (đúng tỉ lệ thế giới) + phần mỗi quận đã vẽ (lam khác nen), chồng theo mặt nạ mềm.
#   Ra: work/ban-do-lon.png (3 điểm ảnh/đơn vị, để soát), src/assets-goc/ban-do/ban-do-lon.webp (8192 rộng),
#       src/assets/ban-do/ban-do-lon.webp (4096 rộng, mức Tiết kiệm).
#   python tools/ban-do-lon.py            (gộp lại từ work/quan-*)
#   python tools/ban-do-lon.py xuat       (chỉ xuất webp từ work/ban-do-lon.png đã có)
import os, json, sys
import numpy as np
from PIL import Image
from scipy import ndimage as ndi
Image.MAX_IMAGE_PIXELS = None
GOC = 'src/assets-goc/ban-do/Hidden-map - Backup.webp'; WW, WH = 3556, 2000; TS = 512; S2 = 3.0
MW, MH = round(WW * S2), round(WH * S2)
if 'xuat' not in sys.argv:
    G = Image.open(GOC).convert('RGB')
    nen_full = np.asarray(G.resize((MW, MH), Image.LANCZOS)).copy(); print('nền', MW, MH, flush=True)
    for q in range(30):
        d = f'work/quan-{q}/'
        if not os.path.exists(d + 'lam.png'): continue
        K = json.load(open(d + 'bocuc.json', encoding='utf-8'))['K']; ox, oy = K[0] * TS, K[1] * TS
        lam = np.asarray(Image.open(d + 'lam.png').convert('RGB'), np.int16); nen = np.asarray(Image.open(d + 'nen.png').convert('RGB'), np.int16)
        df = ndi.gaussian_filter(np.abs(lam - nen).max(2).astype(np.float32), 1.5)
        m = df > 9; m = ndi.binary_opening(m, iterations=1); m = ndi.binary_dilation(m, iterations=5)
        a = ndi.gaussian_filter(m.astype(np.float32), 3); a = np.clip(a * 1.4, 0, 1)
        H, W = a.shape; x1, y1 = min(MW, ox + W), min(MH, oy + H); a = a[:y1 - oy, :x1 - ox]
        reg = nen_full[oy:y1, ox:x1].astype(np.float32); src = lam[:y1 - oy, :x1 - ox].astype(np.float32)
        nen_full[oy:y1, ox:x1] = (reg * (1 - a[..., None]) + src * a[..., None]).astype(np.uint8)
        print('quận', q, 'phần vẽ', round(float(a.mean()) * 100, 1), '%', flush=True)
    big = Image.fromarray(nen_full); del nen_full
    big.save('work/ban-do-lon.png', compress_level=1)
else:
    big = Image.open('work/ban-do-lon.png').convert('RGB')
for out, w, q in (('src/assets-goc/ban-do/ban-do-lon.webp', 8192, 88), ('src/assets/ban-do/ban-do-lon.webp', 4096, 84)):
    os.makedirs(os.path.dirname(out), exist_ok=True)
    h = round(w * WH / WW); big.resize((w, h), Image.LANCZOS).save(out, 'WEBP', quality=q, method=6)
    print(out, w, h, os.path.getsize(out) // 1024, 'KB', flush=True)
