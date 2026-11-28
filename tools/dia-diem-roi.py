# Địa điểm dạng HÌNH RỜI, làm y như hình sự kiện (2026-11-29): mỗi nơi một ảnh nét mực trên nền xanh (tools/hinh-roi.py ve),
# tách nền trước rồi khử xanh; không bệ, không đất. Đặt ở chỗ hợp lý (tools/quan-co.py dat) rồi ghép lên 2 bản đồ:
#   mo  = bản đồ đã khám phá gốc (Hidden-map - Backup, chưa vẽ nơi nào);  an = bản đồ chưa khám phá (Hidden-map).
#   python tools/dia-diem-roi.py ve <quận>     -> work/dia-diem-roi/q<quận>/<id>.png
#   python tools/dia-diem-roi.py ghep <quận>   -> work/dia-diem-roi/q<quận>/ghep-mo.jpg, ghep-an.jpg
import sys, os, json, subprocess, importlib.util
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
Image.MAX_IMAGE_PIXELS = None
A = sys.argv[1:]; q = int(A[1]); OD = f'work/dia-diem-roi/q{q}/'; os.makedirs(OD, exist_ok=True)
sys.argv = ['x']
s = importlib.util.spec_from_file_location('qc', 'tools/quan-co.py'); qc = importlib.util.module_from_spec(s); s.loader.exec_module(qc)
THEM = ". Every gap inside and around the subject shows the same flat green background; there is NO white paper and NO white area anywhere"
D = json.load(open(f'work/quan-co/q{q}/dat.json', encoding='utf-8'))
if A[0] == 've':
    for x in D:
        ra = OD + f"{x['id']}.png"
        if os.path.exists(ra) and not os.environ.get('VE_LAI'): continue
        ten = f"dd-q{q}-{x['id']}"; mo = qc.MO.get(x['t'], qc.MO['phe']) + '. ' + qc.quy(x['t'])[0].replace('of its cell', 'of the picture')
        subprocess.run([sys.executable, 'tools/hinh-roi.py', 've', ten, mo + THEM], check=True, env=dict(os.environ, SEED=str(41 + x['id'])))
        Image.open(f'work/hinh-roi/{ten}.png').save(ra); print(x['id'], x['t'], 'xong', flush=True)
    print('HET', flush=True)
elif A[0] == 'ghep':
    S = 2.5; x0, y0, x1, y1 = qc.khung(q)
    for ban, f in (('mo', 'Hidden-map - Backup.webp'), ('an', 'Hidden-map.webp')):
        G = Image.open('src/assets-goc/ban-do/' + f).convert('RGB'); gw, gh = G.size
        nen = G.crop((int(x0 * gw / 3556), int(y0 * gh / 2000), int(x1 * gw / 3556), int(y1 * gh / 2000))).resize((int((x1 - x0) * S), int((y1 - y0) * S)), Image.LANCZOS).convert('RGBA')
        for x in sorted(D, key=lambda d: d['y']):
            p = OD + f"{x['id']}.png"
            if not os.path.exists(p): continue
            h = Image.open(p); w = int(x['w'] * S); h = h.resize((w, max(1, int(w * h.height / h.width))), Image.LANCZOS)
            px, py = int((x['x'] - x0) * S - w / 2), int((x['y'] - y0) * S - h.height)
            A_ = np.asarray(h)[..., 3].astype(np.float32) / 255; sh = Image.new('RGBA', nen.size, (0, 0, 0, 0))   # bóng đổ sát hình
            sh.paste(Image.new('RGBA', h.size, (35, 22, 10, 255)), (px + max(1, int(w * 0.015)), py + max(1, int(w * 0.012))), Image.fromarray((A_ * 110).astype(np.uint8)))
            nen = Image.alpha_composite(nen, sh.filter(ImageFilter.GaussianBlur(max(1.2, w * 0.012))))
            l = Image.new('RGBA', nen.size, (0, 0, 0, 0)); l.paste(h, (px, py)); nen = Image.alpha_composite(nen, l)
        nen.convert('RGB').save(OD + f'ghep-{ban}.jpg', quality=90); print('ghép', ban, flush=True)
