# Sửa lệch dọc (2026-11-28): nền mỗi quận từng cắt bằng tỉ lệ NGANG cho cả chiều dọc (ảnh gốc 4128×2304 không đúng 16:9 của thế giới 3556×2000)
# -> mọi thứ đã vẽ bị dịch lên trên, càng xuống càng lệch (tới ~15 đơn vị ở đáy). Kéo giãn dọc theo f = (Gw/WW)/(Gh/WH):
#   python tools/can-doc.py o      -> ô ảnh src/assets/ban-do/o/<mức> (+ bảng O_ANH.o)
#   python tools/can-doc.py quan   -> work/quan-*/lam.png, nen.png, ra/v*.json (để vẽ tiếp khớp)
import sys, os, glob, json, re, math
import numpy as np
from PIL import Image
GW, GH, WW, WH = 4128, 2304, 3556, 2000
F = (GW / WW) / (GH / WH); TS = 512; S2 = 3.0; MUC = {0: 0.75, 1: 1.5, 2: 3.0}
print('f =', F)
if sys.argv[1] == 'o':
    co = {}
    CHI = [int(x) for x in sys.argv[2:]] or list(MUC)   # chỉ các mức này (mức khác chỉ đọc lại danh sách)
    for lv in MUC:
        od = f'src/assets/ban-do/o/{lv}/'; T = {}
        if lv not in CHI:
            co[str(lv)] = sorted(os.path.basename(f)[:-5] for f in glob.glob(od + '*.webp')); continue
        for fn in glob.glob(od + '*.webp'):
            tx, ty = map(int, os.path.basename(fn)[:-5].split('-')); T[(tx, ty)] = fn
        ymax = max(ty for _, ty in T) + 2; L = []
        for tx in sorted({tx for tx, _ in T}):
            col = Image.new('RGBA', (TS, ymax * TS), (0, 0, 0, 0))
            for ty in range(ymax):
                if (tx, ty) in T: col.paste(Image.open(T[(tx, ty)]).convert('RGBA'), (0, ty * TS))
            moi = col.resize((TS, round(ymax * TS * F)), Image.LANCZOS)
            for ty in range(ymax):
                c = moi.crop((0, ty * TS, TS, ty * TS + TS)); fn = od + f'{tx}-{ty}.webp'
                if c.getchannel('A').getbbox() is None:
                    if os.path.exists(fn): os.remove(fn)
                    continue
                c.save(fn, 'WEBP', quality=86, method=6); L.append(f'{tx}-{ty}')
        co[str(lv)] = sorted(L); print('mức', lv, len(T), '->', len(L), flush=True)
    p = 'src/game/core2/03d-o-anh.js'; t = open(p, encoding='utf-8').read(); j = json.loads(re.search(r'O_ANH=(\{.*\});', t).group(1)); j['o'] = co
    t = re.sub(r'O_ANH=\{.*\};', lambda _: 'O_ANH=' + json.dumps(j, separators=(',', ':')) + ';', t); open(p, 'w', encoding='utf-8', newline='\n').write(t)
elif sys.argv[1] == 'quan':
    for q in range(30):
        d = f'work/quan-{q}/'
        if not os.path.exists(d + 'bocuc.json') or os.path.exists(d + 'can-doc.ok'): continue
        K = json.load(open(d + 'bocuc.json', encoding='utf-8'))['K']; c0 = K[1] * TS * (1 / F - 1)   # hàng cũ = c0 + hàng mới / F
        for nm in ('lam.png', 'nen.png'):
            if os.path.exists(d + nm):
                im = Image.open(d + nm).convert('RGB'); im.transform(im.size, Image.AFFINE, (1, 0, 0, 0, 1 / F, c0), Image.BICUBIC).save(d + nm)
        for f in glob.glob(d + 'ra/v*.json'):
            if not re.fullmatch(r'v\d{3}\.json', os.path.basename(f)): continue
            v = json.load(open(f)); v['y'] = int(round((v['y'] - c0) * F)); json.dump(v, open(f, 'w'))
        open(d + 'can-doc.ok', 'w').write(str(F)); print('quận', q, flush=True)
