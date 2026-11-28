# THỬ (2026-11-29): Qwen vẽ lại CẢ bản đồ một lượt, có sẵn mọi công trình địa điểm.
#   Ảnh 1 (Qwen sửa): giấy Transition-map + địa hình bản đồ gốc in mờ (giữ đúng chỗ núi sông, vì ô đất của game đo từ ảnh)
#                     + phác hình công trình (tools/phac-mau.py) đúng vị trí, đúng cỡ từng nơi trong bố cục cố định (core2/03e).
#   Ảnh 2 (mẫu): bản đồ gốc đã khám phá.
#   Soát: đo từng nơi có thành công trình không (so với bản đồ gốc ở cùng chỗ), đếm theo loại, cắt lưới ảnh từng nơi để xem.
#   python tools/ban-do-mot-luot.py huong      -> work/mot-luot/huong.png (ảnh hướng dẫn)
#   python tools/ban-do-mot-luot.py ve [res]   -> work/mot-luot/ra.png
#   python tools/ban-do-mot-luot.py soat       -> work/mot-luot/soat.json, soat-<n>.jpg
import sys, os, json, random, importlib.util
import numpy as np
from PIL import Image, ImageDraw, ImageEnhance
from scipy import ndimage as ndi
Image.MAX_IMAGE_PIXELS = None
A = sys.argv[1:]; sys.argv = ['x']; WW, WH = 3556, 2000; OW = 2560; OH = round(OW * WH / WW); S = OW / WW
D = 'work/mot-luot/'; os.makedirs(D, exist_ok=True)
def nap(t, p):
    s = importlib.util.spec_from_file_location(t, p); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
pm = nap('pm', 'tools/phac-mau.py')
THIEN = {'nui', 'rung', 'hoang', 'song', 'bien'}
DU_PHONG = {'linhdia': 'ancu', 'como': 'phe', 'yeusao': 'phe', 'ma': 'phe', 'sao': 'khoang', 'thien': 'bicanh', 'ai': 'thanh', 'cho': 'tran'}
J = json.load(open('work/noi-tam.json', encoding='utf-8'))['o']

def hop(n):
    xs = [c[0] for c in n['c']]; ys = [c[1] for c in n['c']]
    return (min(xs) - 17) * S, (min(ys) - 22) * S, (max(xs) + 17) * S, (max(ys) + 12) * S

if A[0] == 'huong':
    giay = Image.open('src/assets-goc/ban-do/Transition-map.webp').convert('RGB').resize((OW, OH), Image.LANCZOS)
    goc = Image.open('src/assets-goc/ban-do/Hidden-map - Backup.webp').convert('RGB').resize((OW, OH), Image.LANCZOS)
    goc = ImageEnhance.Color(goc).enhance(0.5)
    im = Image.blend(giay, goc, 0.4); rnd = random.Random(5); dem = {}
    for n in sorted(J, key=lambda n: hop(n)[3]):        # xa trước, gần sau
        t = n['t']
        if t in THIEN: continue
        f = pm.MAU.get(t) or pm.MAU.get(DU_PHONG.get(t, ''), None) or pm.MAU['phe']
        lop = f(hop(n), rnd); d = ImageDraw.Draw(im)
        for day, g in sorted(lop, key=lambda q: q[0]): g(d)
        dem[t] = dem.get(t, 0) + 1
    im.save(D + 'huong.png'); json.dump(dem, open(D + 'huong.json', 'w')); print('phác', sum(dem.values()), 'nơi', dem, flush=True)

elif A[0] == 've':
    m = nap('m', 'tools/quan-ve.py'); lo = nap('lo', 'tools/quan-ve-lo.py'); res = int(A[1]) if len(A) > 1 else 1792
    ref = D + 'mau.png'; Image.open('src/assets-goc/ban-do/Hidden-map - Backup.webp').convert('RGB').resize((OW, OH), Image.LANCZOS).save(ref)
    lo.up(D + 'huong.png'); lo.up(ref)
    P = ("Image 1 is an aged blank paper sheet with a faint print of a fantasy world map and many small grey-brown pencil SKETCHES of buildings "
         "(walled cities, towns, villages, mountain sects with stairways and pagodas, temples, huts, ruins, mines, cave shrines). "
         "Image 2 is the finished antique hand-painted Chinese fantasy world map of the same land. "
         "Paint the complete finished map on the paper of image 1, in exactly the ink-and-wash style and colors of image 2: "
         "keep every mountain, river, lake, coast, forest and the decorative frame exactly where image 1 shows them. "
         "Turn EVERY building sketch of image 1 into a finished ink-painted settlement of the same kind, at exactly the same spot and the same size, standing on its ground. "
         "Do not skip any sketch, do not move them, and do not add any buildings where image 1 has no sketch. No text, no labels.")
    w = m.wf('huong.png', P, int(os.environ.get('SEED', 11)), 'mot-luot', img2='mau.png', res=res)
    lo.chay(w, D + 'ra.png'); print('xong', Image.open(D + 'ra.png').size, flush=True)

elif A[0] == 'soat':
    ra = Image.open(D + 'ra.png').convert('RGB').resize((OW, OH), Image.LANCZOS)
    goc = Image.open('src/assets-goc/ban-do/Hidden-map - Backup.webp').convert('RGB').resize((OW, OH), Image.LANCZOS)
    # "có công trình" = nhiều nét thẳng / mảng mái: dùng độ lệch so với bản đồ gốc + độ chi tiết tăng lên ở hộp của nơi đó
    a = np.asarray(ra, np.float32).mean(2); b = np.asarray(goc, np.float32).mean(2)
    chi = lambda x: ndi.gaussian_filter(np.abs(x - ndi.gaussian_filter(x, 1.5)), 2)
    ca, cb = chi(a), chi(b); kq = []; dat = {}
    for n in J:
        if n['t'] in THIEN: continue
        x0, y0, x1, y1 = [int(v) for v in hop(n)]
        tang = float((ca[y0:y1, x0:x1] - cb[y0:y1, x0:x1]).mean()); lech = float(np.abs(a - b)[y0:y1, x0:x1].mean())
        co = tang > 1.2 or lech > 22; kq.append({'id': n['id'], 't': n['t'], 'tang': round(tang, 2), 'lech': round(lech, 1), 'co': co})
        q = dat.setdefault(n['t'], [0, 0]); q[0] += 1; q[1] += co
    json.dump({'loai': dat, 'noi': kq}, open(D + 'soat.json', 'w'), ensure_ascii=False)
    print('có công trình:', sum(k['co'] for k in kq), '/', len(kq), {k: f'{v[1]}/{v[0]}' for k, v in dat.items()}, flush=True)
    # lưới ảnh từng nơi (khung đỏ = máy đo là thiếu)
    C = 120; cols = 12; per = cols * 8
    for p in range(0, len(kq), per):
        L = kq[p:p + per]; out = Image.new('RGB', (cols * C, ((len(L) + cols - 1) // cols) * (C + 14)), 'white'); dr = ImageDraw.Draw(out)
        for i, k in enumerate(L):
            n = next(x for x in J if x['id'] == k['id']); x0, y0, x1, y1 = hop(n); cx, cy = (x0 + x1) / 2, (y0 + y1) / 2; r = max(x1 - x0, y1 - y0) * 0.8 + 10
            c = ra.crop((int(cx - r), int(cy - r), int(cx + r), int(cy + r))).resize((C, C)); X, Y = (i % cols) * C, (i // cols) * (C + 14)
            out.paste(c, (X, Y + 14)); dr.text((X + 2, Y + 1), f"{k['id']} {k['t']}", fill='red' if not k['co'] else 'black')
            if not k['co']: dr.rectangle((X, Y + 14, X + C - 1, Y + 14 + C - 1), outline='red', width=2)
        out.save(D + f'soat-{p // per}.jpg', quality=85)
