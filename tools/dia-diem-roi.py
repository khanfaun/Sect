# Địa điểm dạng HÌNH RỜI (2026-11-29): mỗi nơi một ảnh trên nền xanh, tách nền trước rồi khử xanh (tools/hinh-roi.py),
# đặt ở chỗ hợp lý (tools/quan-co.py dat) rồi ghép lên 2 bản đồ (không bóng đổ):
#   chỉ ghép lên bản đồ đã khám phá gốc (Hidden-map - Backup), không dùng bản chưa mở nữa.
# Bản 2 (người dùng 2026-11-29): CHỈ dùng bảng màu trích từ bản đồ (BANG), không xanh lá, không trắng toát; góc máy cố định
# xiên 45° từ trên xuống, mặt chính quay về người xem; tông môn hoành tráng (núi nhỏ / lầu các lơ lửng, mây nét cuộn vắt ngang);
# nhiều ảnh mẫu cắt từ bản đồ đã vẽ (work/dia-diem-roi/mau/) để đồng bộ nét vẽ. Sau khi tách: nắn màu (hết xanh, chặn độ sáng).
#   python tools/dia-diem-roi.py ve <quận>     -> work/dia-diem-roi/q<quận>/<id>.png   (VE_LAI=1 vẽ lại cả)
#   python tools/dia-diem-roi.py ghep <quận>   -> work/dia-diem-roi/q<quận>/ghep-mo.jpg
import sys, os, json, importlib.util
import numpy as np
from PIL import Image
Image.MAX_IMAGE_PIXELS = None
A = sys.argv[1:]; q = int(A[1]) if len(A) > 1 and A[1].isdigit() else 0; OD = f'work/dia-diem-roi/q{q}/'; os.makedirs(OD, exist_ok=True)
sys.argv = ['x']
def nap(t, p):
    s = importlib.util.spec_from_file_location(t, p); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
qc = nap('qc', 'tools/quan-co.py'); hr = nap('hr', 'tools/hinh-roi.py')
_d = f'work/quan-co/q{q}/dat.json'
if not os.path.exists(_d): _d = f'src/assets-goc/dia-diem-roi/du-lieu/dat-q{q}.json'   # phiên mới: work/ trống
D = json.load(open(_d, encoding='utf-8')) if os.path.exists(_d) else []

# bảng màu chính của bản đồ (k-means 10 màu trên Hidden-map - Backup) + 2 màu phụ hiếm
BANG = ['#3d2c1d', '#56422c', '#6c5439', '#816747', '#977955', '#ad8c60', '#c09c6b', '#cda979', '#d7b587', '#e0c198']
PHU = ['#8e9a9b', '#7d7550']
SANG_MAX = (0xe0, 0xc1, 0x98)
MAU = ['src/assets-goc/dia-diem-roi/mau/may-nguoi-dung.webp', 'src/assets-goc/dia-diem-roi/mau/tong-0.webp', 'src/assets-goc/dia-diem-roi/mau/tong-2.webp',
       'src/assets-goc/dia-diem-roi/mau/thanh-0.webp', 'src/assets-goc/dia-diem-roi/mau/tutran-3.webp']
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

# tông môn kiểu ảnh mẫu người dùng (2026-11-29): núi chính phủ kín điện các xếp tầng như một thành trên núi, bậc thang giữa;
# đảo đá lơ lửng mang chùa tháp, thác nước đổ xuống từ mép đảo; xích sắt nối đảo với núi; mây cuộn nét quanh đỉnh
TONG2 = ["a grand immortal sect: one large steep mountain whose whole upper half is densely covered by tiers of palace halls, pagodas and terraces like a city climbing the peak, "
         "a long central stone stairway from a gateway at the foot to the great hall at the summit; behind and above it four small FLOATING rock islands with jagged hanging roots, "
         "each crowned by a pagoda or palace, thin waterfalls pouring down from the islands' edges; a few pines on the slopes",
         "a grand immortal sect on a steep peak: the great hall and a tall pagoda on top, many halls on stepped terraces down the slopes with stairways between them; "
         "ONE large floating rock island above the peak carrying a palace, tied to the mountain by two long iron chains; "
         "curly ink LINE-ART scroll clouds wrapping around the island and the summit (outlined curls with cream fill, not soft mist)",
         "a grand immortal sect: a cluster of three steep peaks joined by bridges, palace halls and pagodas on every summit, a stairway up the middle peak, "
         "two small floating islands with pavilions drifting beside the peaks with waterfalls falling from them, bands of line-art scroll clouds between the peaks"]
THEM = ". Every gap inside and around the subject shows the same flat green background; there is NO white paper and NO white area anywhere"

def hong(im):
    """Hình rời hỏng: viền ngoài còn đặc (không tách được nền) hoặc phủ gần kín khung."""
    a = np.asarray(im.convert('RGBA'))[..., 3] > 24; h, w = a.shape; b = max(2, w // 64)
    vien = np.concatenate([a[:b].ravel(), a[-b:].ravel(), a[:, :b].ravel(), a[:, -b:].ravel()]).mean()
    ys, xs = np.nonzero(a)
    if not len(xs): return True
    o = a[ys.min():ys.max() + 1, xs.min():xs.max() + 1]   # trong khung bao: hình rời thật có góc trong suốt; cảnh vẽ kín thì đặc gần hết
    return vien > 0.25 or a.mean() > 0.8 or o.mean() > 0.9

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

if A[0] == 'tong2':   # vẽ thử 3 biến thể tông môn theo mô tả ảnh mẫu (thêm tong-ref-*.png vào ảnh mẫu nếu có)
    m = nap('m', 'tools/quan-ve.py'); lo = nap('lo', 'tools/quan-ve-lo.py')
    xanh = 'work/dia-diem-roi/nen-xanh.png'; os.makedirs('work/dia-diem-roi', exist_ok=True); Image.new('RGB', (1024, 1024), (0, 255, 0)).save(xanh); lo.up(xanh)
    ref = []   # ảnh mẫu tông môn người dùng: tong-ref-1/2 dạng .png hoặc .webp (webp đổi sang png trước khi gửi ComfyUI)
    for i in (1, 2):
        for ext in ('png', 'webp', 'jpg'):
            f = f'src/assets-goc/dia-diem-roi/mau/tong-ref-{i}.{ext}'
            if os.path.exists(f):
                os.makedirs('work/dia-diem-roi', exist_ok=True); g = f'work/dia-diem-roi/tong-ref-{i}.png'
                Image.open(f).convert('RGB').save(g); ref.append(g); break
    print('ảnh mẫu tông môn:', ref, flush=True)
    mau = ref + MAU[:3]
    for f in mau: lo.up(f)
    od = OD + 'tong2/'; os.makedirs(od, exist_ok=True)
    for i, mo in enumerate(TONG2):
        P = ("Image 1 is a blank flat green canvas. The other images are samples of an antique hand-painted Chinese fantasy world map (style references only). "
             "On the green canvas paint ONE single isolated asset for that map: " + mo + ". SIZE: the largest and most magnificent piece. "
             + CAM + ' ' + NET.replace('sample images 2 to 6', 'sample images') + ' ' + MAUSAC + " Centered, complete, nothing cut off, no ground plane around it, no scenery, no text, no frame" + THEM + '.')
        w = m.wf('nen-xanh.png', P, 501 + i, f'tong2-{i}', img2=os.path.basename(mau[0]), res=int(os.environ.get('RES', 512)))
        for j, f in enumerate(mau[1:]):
            k = str(40 + j); w[k] = {'class_type': 'LoadImage', 'inputs': {'image': os.path.basename(f)}, '_meta': {'title': f'Mẫu {j + 3}'}}
            w['8']['inputs'][f'images.image_{j + 3}'] = [k, 0]
        xr = od + f'{i}-xanh.png'; lo.chay(w, xr)
        nan_mau(hr.cat_sat(hr.tach_xanh(Image.open(xr)))).save(od + f'{i}.png'); print('tông môn', i, 'xong', flush=True)
    print('HET', flush=True)
elif A[0] == 've':
    m = nap('m', 'tools/quan-ve.py'); lo = nap('lo', 'tools/quan-ve-lo.py')
    xanh = 'work/dia-diem-roi/nen-xanh.png'; os.makedirs('work/dia-diem-roi', exist_ok=True); Image.new('RGB', (1024, 1024), (0, 255, 0)).save(xanh); lo.up(xanh)
    for f in MAU: lo.up(f)
    for x in D:
        ra = OD + f"{x['id']}.png"
        if os.path.exists(ra) and not os.environ.get('VE_LAI'): continue
        mo = TONG if x['t'] == 'tong' else qc.MO.get(x['t'], qc.MO['phe'])
        P = ("Image 1 is a blank flat green canvas. Images 2 to 6 are samples cut from an antique hand-painted Chinese fantasy world map (style references only). "
             "On the green canvas paint ONE single isolated asset for that map: " + mo + ". " + qc.quy(x['t'])[0].replace('of its cell', 'of the picture') + ". "
             + CAM + ' ' + NET + ' ' + MAUSAC + " Centered, complete, nothing cut off, no ground plane, no scenery around it, no text, no frame" + THEM + '.')
        w = m.wf('nen-xanh.png', P, 41 + x['id'] + int(os.environ.get('SEED', 0)), f"ddr-q{q}-{x['id']}", img2=os.path.basename(MAU[0]), res=int(os.environ.get('RES', 512)))
        for i, f in enumerate(MAU[1:]):                     # thêm ảnh mẫu 3..6 vào bộ mã hoá
            k = str(40 + i); w[k] = {'class_type': 'LoadImage', 'inputs': {'image': os.path.basename(f)}, '_meta': {'title': f'Mẫu {i + 3}'}}
            w['8']['inputs'][f'images.image_{i + 3}'] = [k, 0]
        xr = OD + f"{x['id']}-xanh.png"; lo.chay(w, xr)
        hinh = hr.cat_sat(hr.tach_xanh(Image.open(xr)))        # tách nền trước, khử xanh sau
        nan_mau(hinh).save(ra); print(x['id'], x['t'], 'xong', flush=True)
    print('HET', flush=True)
elif A[0] in ('het', 'ghephet'):
    # CẢ BẢN ĐỒ theo bố trí mới (bo-tri-plan.json, 320 nơi). Tông môn xoay vòng 4 kiểu (TONG + TONG2) và thêm nét riêng
    # để không tông môn nào giống hệt nhau (người dùng 2026-11-29). Ra work/dia-diem-roi/het/<id>.png
    #   python tools/dia-diem-roi.py het       (vẽ, bỏ qua hình đã có; VE_LAI=1 vẽ lại)
    #   python tools/dia-diem-roi.py ghephet   -> work/dia-diem-roi/het/ghep-mo.jpg (cả bản đồ, 1.0 điểm ảnh/đơn vị)
    pf = 'work/bo-tri/plan.json'
    if not os.path.exists(pf): pf = 'src/assets-goc/dia-diem-roi/du-lieu/bo-tri-plan.json'
    N = [x for x in json.load(open(pf, encoding='utf-8'))['noi'] if x['t'] not in ('song', 'bien')]
    OD = 'work/dia-diem-roi/het/'; os.makedirs(OD, exist_ok=True)
    W = {'tong': 210, 'thanh': 99, 'tuthanh': 99, 'tutran': 75, 'ma': 75}
    # tông môn theo phái (tham khảo tiên hiệp): mỗi tông một phái + một trong 4 dáng núi -> không cái nào giống hệt
    RIENG = ['an orthodox righteous sect: dignified grand halls with dark bronze roofs, a great bell tower and a huge stone plaza for disciples',
             'a demonic sect: dark jagged cliffs, spiky black-tiled halls, blood-red lanterns and banners, skull-carved gateway, sinister twisted spires',
             'an alchemy sect: many pill-furnace towers and huge bronze cauldrons sending thin smoke, herb terraces cut into the slopes, a medicine-pill pagoda',
             'a formation-array sect: giant engraved array circles on the terraces, rings of rune-carved stone pillars, a glowing array diagram on the summit plaza',
             'a weapon-forging sect: great forge halls with tall chimneys and furnace glow, giant anvils, huge swords and spears stuck upright in the rock',
             'a soul-refining ghost sect: gloomy halls among dead trees, hanging soul banners and paper lanterns, wisps of ghost fire, a dark soul pagoda',
             'a poison sect: halls on stilts over murky pools, poison-vine covered pavilions, serpent and scorpion statues, cauldrons of bubbling venom',
             'a sword sect: a sword-shaped stone spire beside the main hall, sword forests of planted blades, halls on razor-sharp cliffs',
             'a Buddhist temple sect: golden-roofed monasteries, stupas and a giant seated Buddha carved into the cliff, prayer-flag lines',
             'a beast-taming sect: cliff caves and pens for spirit beasts, giant beast skulls at the gate, crane and tiger statues',
             'a talisman sect: halls hung with long paper talisman strips, a tall scripture tower, ink-stone terraces',
             'a puppet sect: mechanical towers with gears, rows of wooden giant puppets standing guard along the stairway']
    tongs = [x for x in N if x['t'] == 'tong']
    BIEN = {  # nét riêng từng nơi để cùng loại không giống hệt
      'thanh': ['square plan with a moat and drawbridge', 'built along a river bank with a stone bridge', 'a tall drum tower at the centre', 'double walls and a grand palace on a terrace', 'a large city on a hill with stepped streets'],
      'tuthanh': ['with a floating pagoda above the gate', 'with a tall spirit-beacon tower', 'with a teleport array plaza', 'with many auction houses and banner poles'],
      'tran': ['by a little stream with a wooden bridge', 'with a temple and an old banyan', 'with a watermill', 'surrounded by small rice fields', 'with an inn and a lantern pole', 'with a well and a drying yard'],
      'tutran': ['with a tea house and a pill shop', 'with a small pagoda', 'with a teleport stele', 'with a beast stable'],
      'cho': ['with a big central pavilion', 'along a covered street'],
      'dong': ['with a waterfall beside the mouth', 'with a stone door half open', 'with stalactites at the mouth'],
      'como': ['with a stone spirit-road of statues', 'with a sunken pyramid of stone', 'with a broken tomb gate'],
      'linhdia': ['with a spirit tree', 'with floating spirit stones', 'with crystal rocks'],
      'bicanh': ['a cracked space rift with floating rocks', 'a tall stone gate with chains', 'a pit with a spiral stairway'],
      'phe': ['with a collapsed watchtower', 'with a burned temple'],
      'khoang': ['with a pulley tower', 'with a quarry pit'],
      'ditich': ['with a half-buried giant statue', 'with a broken altar', 'with a ruined pagoda'],
      'yeusao': ['inside a hollow giant tree', 'in a rock crevice with webs'],
      'duoc': ['with a small pharmacy hut', 'with a spirit herb pond'],
      'ancu': ['by a small pond', 'on a rock ledge with a tea table'],
      'nui': ['with a pagoda on top', 'with twin peaks', 'with a cliff waterfall'],
      'rung': ['with an old giant tree', 'bamboo grove'],
      'hoang': ['with a lone dead tree', 'with bleached bones'],
    }
    if A[0] == 'het':
        m = nap('m', 'tools/quan-ve.py'); lo = nap('lo', 'tools/quan-ve-lo.py')
        LON = ('tong', 'thanh', 'tuthanh', 'ma')   # tông môn / thế lực / thành: 1024, còn lại 512 (người dùng 2026-11-29)
        for r_ in (512, 1024): Image.new('RGB', (r_, r_), (0, 255, 0)).save(f'work/dia-diem-roi/nen-xanh-{r_}.png'); lo.up(f'work/dia-diem-roi/nen-xanh-{r_}.png')
        ref = []
        for i in (1, 2):
            for ext in ('png', 'webp', 'jpg'):
                f = f'src/assets-goc/dia-diem-roi/mau/tong-ref-{i}.{ext}'
                if os.path.exists(f): g = f'work/dia-diem-roi/tong-ref-{i}.png'; Image.open(f).convert('RGB').save(g); ref.append(g); break
        for f in MAU + ref: lo.up(f)
        CHI = [x for x in N if not A[1:] or str(x['id']) in A[1:]]
        for x in sorted(CHI, key=lambda d: d['t'] != 'tong'):
            ra = OD + f"{x['id']}.png"
            if os.path.exists(ra) and not os.environ.get('VE_LAI'): continue
            mau = MAU
            if x['t'] == 'tong':
                k = tongs.index(x); v = k % 4; mo = (TONG if v == 0 else TONG2[v - 1]) + ', ' + RIENG[k % len(RIENG)]
                if v > 0 and ref: mau = ref + MAU[:3]
                cg = 'SIZE: the most magnificent piece. FRAMING: about 70% of the canvas width, fully inside the canvas with a clear green margin on every side; nothing touches the edges, nothing cut off'
            else:
                ds = [y for y in N if y['t'] == x['t']]; k = ds.index(x); bt = BIEN.get(x['t'], [])
                mo = qc.MO.get(x['t'], qc.MO['phe']) + ((', ' + bt[k % len(bt)]) if bt else ''); cg = qc.quy(x['t'])[0].split(' — ')[-1].split(',')[0] if ' — ' in qc.quy(x['t'])[0] else ''; cg = ('DETAIL: ' + cg + '. ' if cg else '') + 'FRAMING: the asset is drawn large, about 70% of the canvas width, fully inside the canvas with a clear green margin on every side (top, bottom, left, right); nothing touches or crosses the edges, nothing cut off; highly detailed'
            P = ("Image 1 is a blank flat green canvas. The other images are samples cut from an antique hand-painted Chinese fantasy world map (style references only). "
                 "On the green canvas paint ONE single isolated asset for that map: " + mo + ". " + cg + ". "
                 + CAM + ' ' + NET.replace('sample images 2 to 6', 'sample images') + ' ' + MAUSAC + " Centered, complete, nothing cut off, no ground plane, no scenery around it, no text, no frame" + THEM + '.')
            rs = 1024 if x['t'] in LON else 512
            w = m.wf(f'nen-xanh-{rs}.png', P, 41 + x['id'] + int(os.environ.get('SEED', 0)), f"ddr-het-{x['id']}", img2=os.path.basename(mau[0]), res=rs)
            for i, f in enumerate(mau[1:]):
                kk = str(40 + i); w[kk] = {'class_type': 'LoadImage', 'inputs': {'image': os.path.basename(f)}, '_meta': {'title': f'Mẫu {i + 3}'}}
                w['8']['inputs'][f'images.image_{i + 3}'] = [kk, 0]
            xr = OD + f"{x['id']}-xanh.png"
            for thu in range(3):   # hình không tách được nền (Qwen vẽ kín cả cảnh, viền đặc) -> vẽ lại hạt khác
                if thu: w['10']['inputs']['noise_seed'] += 1000
                lo.chay(w, xr); h = nan_mau(hr.tach_xanh(Image.open(xr)))
                if not hong(h): break
                print(x['id'], 'hỏng nền, vẽ lại', flush=True)
            h.save(ra); print(x['id'], x['t'], 'xong', flush=True)
        print('HET', flush=True)
    else:
        S = 1.0
        G = Image.open('src/assets-goc/ban-do/Hidden-map - Backup.webp').convert('RGB')
        nen = G.resize((int(3556 * S), int(2000 * S)), Image.LANCZOS).convert('RGBA')
        for x in sorted(N, key=lambda d: d['y']):
            p = OD + f"{x['id']}.png"
            if not os.path.exists(p): continue
            h = hr.cat_sat(Image.open(p)); w = int(W.get(x['t'], 58) * S * (1.35 if x['t'] == 'tong' else 1.0)); h = h.resize((w, max(1, int(w * h.height / h.width))), Image.LANCZOS)
            l = Image.new('RGBA', nen.size, (0, 0, 0, 0)); l.paste(h, (int(x['x'] * S - w / 2), int(x['y'] * S - h.height))); nen = Image.alpha_composite(nen, l)
        nen.convert('RGB').save(OD + 'ghep-mo.jpg', quality=88); print('ghép xong', flush=True)
elif A[0] == 'ghep':
    S = 2.5; x0, y0, x1, y1 = qc.khung(q)
    for ban, f in (('mo', 'Hidden-map - Backup.webp'),):   # chỉ ghép lên bản đồ ĐÃ MỞ (người dùng 2026-11-29)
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
