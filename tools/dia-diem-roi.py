# Địa điểm dạng HÌNH RỜI (2026-11-29): mỗi nơi một ảnh trên nền xanh, tách nền trước rồi khử xanh (tools/hinh-roi.py),
# đặt ở chỗ hợp lý (tools/quan-co.py dat) rồi ghép lên 2 bản đồ (không bóng đổ):
#   mo = bản đồ đã khám phá gốc (Hidden-map - Backup);  an = bản đồ chưa khám phá (Hidden-map).
# Bản 2 (người dùng 2026-11-29): CHỈ dùng bảng màu trích từ bản đồ (BANG), không xanh lá, không trắng toát; góc máy cố định
# xiên 45° từ trên xuống, mặt chính quay về người xem; tông môn hoành tráng (núi nhỏ / lầu các lơ lửng, mây nét cuộn vắt ngang);
# nhiều ảnh mẫu cắt từ bản đồ đã vẽ (work/dia-diem-roi/mau/) để đồng bộ nét vẽ. Sau khi tách: nắn màu (hết xanh, chặn độ sáng).
#   python tools/dia-diem-roi.py ve <quận>     -> work/dia-diem-roi/q<quận>/<id>.png   (VE_LAI=1 vẽ lại cả)
#   python tools/dia-diem-roi.py ghep <quận>   -> work/dia-diem-roi/q<quận>/ghep-mo.jpg, ghep-an.jpg
import sys, os, json, importlib.util
import numpy as np
from PIL import Image
Image.MAX_IMAGE_PIXELS = None
A = sys.argv[1:]; q = int(A[1]); OD = f'work/dia-diem-roi/q{q}/'; os.makedirs(OD, exist_ok=True)
sys.argv = ['x']
def nap(t, p):
    s = importlib.util.spec_from_file_location(t, p); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
qc = nap('qc', 'tools/quan-co.py'); hr = nap('hr', 'tools/hinh-roi.py')
D = json.load(open(f'work/quan-co/q{q}/dat.json', encoding='utf-8'))

# bảng màu chính của bản đồ (k-means 10 màu trên Hidden-map - Backup) + 2 màu phụ hiếm
BANG = ['#3d2c1d', '#56422c', '#6c5439', '#816747', '#977955', '#ad8c60', '#c09c6b', '#cda979', '#d7b587', '#e0c198']
PHU = ['#8e9a9b', '#7d7550']
SANG_MAX = (0xe0, 0xc1, 0x98)
MAU = ['work/dia-diem-roi/mau/may-nguoi-dung.png', 'work/dia-diem-roi/mau/tong-0.png', 'work/dia-diem-roi/mau/tong-2.png',
       'work/dia-diem-roi/mau/thanh-0.png', 'work/dia-diem-roi/mau/tutran-3.png']
CAM = ("CAMERA (identical for every asset): seen from above at a fixed 45-degree oblique angle looking down — NOT a top-down view and NOT a flat front elevation; "
       "the main facade and the main gate face the viewer, toward the bottom of the image; the place is not rotated sideways and not seen from a corner.")
MAUSAC = ("COLORS: use ONLY this palette taken from the map: " + ', '.join(BANG) + ", with only tiny accents of muted grey-blue " + PHU[0] + " and dull olive-brown " + PHU[1] + ". "
          "The lightest color allowed is " + BANG[-1] + " (aged paper cream): NO pure white anywhere — water, waterfalls, clouds, walls and highlights are cream " + BANG[-1] + " or darker sepia. "
          "NO green anywhere on the asset: trees and foliage are dark brown-olive " + BANG[1] + " / " + BANG[2] + ". Pure green is used ONLY for the flat background.")
NET = ("LINE STYLE: exactly the drawing style of the sample images 2 to 6 (crops of the same map): confident brown-black ink outlines, fine ink hatching, light sepia wash; "
       "every asset drawn with the same line weight and the same level of detail.")
TONG = ("a grand, majestic immortal cultivation sect: a large steep main mountain with tiers of palace halls, pagodas and a long stone stairway rising from a gateway at its foot, "
        "PLUS several small floating rock islands drifting in the air around it, each carrying a pavilion or a small pagoda, some joined to the main peak by hanging chains or slender bridges; "
        "long horizontal bands of clouds cross the scene at different heights, drawn as crisp ink LINE-ART scroll clouds with curly outlined edges and flat cream fill exactly like the clouds in image 2 — "
        "NOT soft smoky mist, NOT airbrushed fog")
THEM = ". Every gap inside and around the subject shows the same flat green background; there is NO white paper and NO white area anywhere"

def nan_mau(im):
    """Nắn màu sau khi tách: điểm ngả xanh lá -> nâu rêu; không sáng hơn màu giấy sáng nhất của bảng."""
    a = np.asarray(im, np.float32).copy(); r, g, b = a[..., 0], a[..., 1], a[..., 2]
    g = np.minimum(g, r * 0.96); a[..., 1] = g
    L = 0.299 * r + 0.587 * g + 0.114 * b; Lm = 0.299 * SANG_MAX[0] + 0.587 * SANG_MAX[1] + 0.114 * SANG_MAX[2]
    k = np.where(L > Lm, Lm / np.maximum(L, 1), 1.0)[..., None]
    a[..., :3] = a[..., :3] * k
    # điểm gần trắng / xám nhạt (ít sắc) -> pha về màu giấy cream
    sat = (a[..., :3].max(2) - a[..., :3].min(2)) / np.maximum(a[..., :3].max(2), 1)
    w = np.clip((0.12 - sat) / 0.12, 0, 1) * np.clip((L - 150) / 50, 0, 1)
    a[..., :3] = a[..., :3] * (1 - w[..., None] * 0.6) + np.array(SANG_MAX, np.float32) * (w[..., None] * 0.6)
    return Image.fromarray(a.clip(0, 255).astype(np.uint8))

if A[0] == 've':
    m = nap('m', 'tools/quan-ve.py'); lo = nap('lo', 'tools/quan-ve-lo.py')
    xanh = 'work/dia-diem-roi/mau/nen-xanh.png'; Image.new('RGB', (1024, 1024), (0, 255, 0)).save(xanh); lo.up(xanh)
    for f in MAU: lo.up(f)
    for x in D:
        ra = OD + f"{x['id']}.png"
        if os.path.exists(ra) and not os.environ.get('VE_LAI'): continue
        mo = TONG if x['t'] == 'tong' else qc.MO.get(x['t'], qc.MO['phe'])
        P = ("Image 1 is a blank flat green canvas. Images 2 to 6 are samples cut from an antique hand-painted Chinese fantasy world map (style references only). "
             "On the green canvas paint ONE single isolated asset for that map: " + mo + ". " + qc.quy(x['t'])[0].replace('of its cell', 'of the picture') + ". "
             + CAM + ' ' + NET + ' ' + MAUSAC + " Centered, complete, nothing cut off, no ground plane, no scenery around it, no text, no frame" + THEM + '.')
        w = m.wf('nen-xanh.png', P, 41 + x['id'] + int(os.environ.get('SEED', 0)), f"ddr-q{q}-{x['id']}", img2=os.path.basename(MAU[0]), res=1024)
        for i, f in enumerate(MAU[1:]):                     # thêm ảnh mẫu 3..6 vào bộ mã hoá
            k = str(40 + i); w[k] = {'class_type': 'LoadImage', 'inputs': {'image': os.path.basename(f)}, '_meta': {'title': f'Mẫu {i + 3}'}}
            w['8']['inputs'][f'images.image_{i + 3}'] = [k, 0]
        xr = OD + f"{x['id']}-xanh.png"; lo.chay(w, xr)
        hinh = hr.cat_sat(hr.tach_xanh(Image.open(xr)))        # tách nền trước, khử xanh sau
        nan_mau(hinh).save(ra); print(x['id'], x['t'], 'xong', flush=True)
    print('HET', flush=True)
elif A[0] == 'ghep':
    S = 2.5; x0, y0, x1, y1 = qc.khung(q)
    for ban, f in (('mo', 'Hidden-map - Backup.webp'), ('an', 'Hidden-map.webp')):
        G = Image.open('src/assets-goc/ban-do/' + f).convert('RGB'); gw, gh = G.size
        nen = G.crop((int(x0 * gw / 3556), int(y0 * gh / 2000), int(x1 * gw / 3556), int(y1 * gh / 2000))).resize((int((x1 - x0) * S), int((y1 - y0) * S)), Image.LANCZOS).convert('RGBA')
        for x in sorted(D, key=lambda d: d['y']):
            p = OD + f"{x['id']}.png"
            if not os.path.exists(p): continue
            h = Image.open(p); w = int(x['w'] * S * (1.35 if x['t'] == 'tong' else 1.0)); h = h.resize((w, max(1, int(w * h.height / h.width))), Image.LANCZOS)
            px, py = int((x['x'] - x0) * S - w / 2), int((x['y'] - y0) * S - h.height)
            # không bóng đổ (người dùng 2026-11-29)
            l = Image.new('RGBA', nen.size, (0, 0, 0, 0)); l.paste(h, (px, py)); nen = Image.alpha_composite(nen, l)
        nen.convert('RGB').save(OD + f'ghep-{ban}.jpg', quality=90); print('ghép', ban, flush=True)
