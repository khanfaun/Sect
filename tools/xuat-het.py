# Xuất lại TOÀN BỘ ô ảnh bản đồ từ phần tranh đã vẽ của mọi quận (2026-11-28):
#   ô ảnh = ảnh nền gốc (đúng tỉ lệ) + phần mỗi quận đã vẽ (lam khác nen), chồng theo mặt nạ mềm -> thứ tự quận không làm mất tranh quận bên
#   (xuat_ve từng quận ghi đè cả khung, quận vẽ sau có thể xoá tranh quận bên ở vùng giáp ranh).
#   python tools/xuat-het.py
import os, glob, json, re, math, shutil, sys
import numpy as np
from PIL import Image
from scipy import ndimage as ndi
Image.MAX_IMAGE_PIXELS = None
GOC = 'src/assets-goc/ban-do/Hidden-map - Backup.webp'; WW, WH = 3556, 2000; TS = 512; S2 = 3.0; MUC = {0: 0.75, 1: 1.5, 2: 3.0}
G = Image.open(GOC).convert('RGB'); MW, MH = round(WW * S2), round(WH * S2)
nen_full = np.asarray(G.resize((MW, MH), Image.LANCZOS)).copy(); print('nền', MW, MH, flush=True)
phu = np.zeros((MH, MW), np.uint8)   # chỗ có tranh (để biết ô nào cần xuất)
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
    phu[oy:y1, ox:x1] |= (a > 0.02).astype(np.uint8)
    print('quận', q, 'phần vẽ', round(float(a.mean()) * 100, 1), '%', flush=True)
co = {}
big = Image.fromarray(nen_full); del nen_full
for lv, sc in MUC.items():
    r = sc / S2; im = big if lv == 2 else big.resize((round(MW * r), round(MH * r)), Image.LANCZOS)
    ph = phu if lv == 2 else np.asarray(Image.fromarray(phu * 255).resize(im.size, Image.BOX)) > 0
    od = f'src/assets/ban-do/o/{lv}/'; shutil.rmtree(od, ignore_errors=True); os.makedirs(od); L = []
    for ty in range(math.ceil(im.size[1] / TS)):
        for tx in range(math.ceil(im.size[0] / TS)):
            if not ph[ty * TS:(ty + 1) * TS, tx * TS:(tx + 1) * TS].any(): continue
            c = im.crop((tx * TS, ty * TS, tx * TS + TS, ty * TS + TS)); c.save(od + f'{tx}-{ty}.webp', 'WEBP', quality=86, method=6); L.append(f'{tx}-{ty}')
    co[str(lv)] = sorted(L); print('mức', lv, len(L), 'ô', flush=True)
p = 'src/game/core2/03d-o-anh.js'; t = open(p, encoding='utf-8').read(); j = json.loads(re.search(r'O_ANH=(\{.*\});', t).group(1)); j['o'] = co
t = re.sub(r'O_ANH=\{.*\};', lambda _: 'O_ANH=' + json.dumps(j, separators=(',', ':')) + ';', t); open(p, 'w', encoding='utf-8', newline='\n').write(t)
