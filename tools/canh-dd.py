# Cảnh bên trong địa điểm (người dùng 2026-11-30): nền tranh 16:9 + công trình rời đặt lên các BỆ ĐẤT BẰNG cố định.
#   - Nền vẽ từ bản phác (phac): núi xa, các bệ đá / thềm đất bằng ở đúng chỗ SLOT, 18% trên cùng để trống (chừa dải NPC).
#     Qwen vẽ lại theo phác nên bệ nằm đúng chỗ -> biết chắc toạ độ đặt công trình (không lơ lửng).
#   - Công trình vẽ trên nền xanh, tách nền trước, khử xanh sau (tools/hinh-roi.py), cùng góc nhìn chính diện hơi từ trên.
#   - Bộ theo đại khu vực (BO: tc Trung Châu, dh Đông Hoang, nt Nam Trạch, tl Tây Lĩnh, bn Bắc Nhạc); tông môn: chinh / ma.
#   python tools/canh-dd.py nen <bộ> <bố cục: tran|thanh|tong>   -> work/canh-dd/nen-<bộ>-<bố cục>.png (+ -phac.png)
#   python tools/canh-dd.py ct <bộ> [khoá…]                        -> work/canh-dd/ct-<bộ>-<khoá>.png
#   python tools/canh-dd.py xuat                                   -> src/assets/canh/*.webp + src/game/data/canh-slot.js
import sys, os, json, importlib.util, random
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
OD = 'work/canh-dd/'; os.makedirs(OD, exist_ok=True)
def nap(t, p):
    s = importlib.util.spec_from_file_location(t, p); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
W, H = 1536, 864
# chỗ đặt công trình: (x, y) = giữa mép trước của bệ (chân công trình), tỉ lệ khung; w = bề ngang bệ (tỉ lệ khung)
SLOT = {
  'tran':  [(.50, .52, .20), (.24, .60, .16), (.76, .58, .16), (.12, .82, .15), (.38, .80, .15), (.62, .82, .15), (.88, .80, .14), (.30, .40, .13), (.70, .40, .13)],
  'thanh': [(.50, .44, .20), (.22, .50, .15), (.78, .48, .15), (.10, .70, .14), (.34, .68, .15), (.62, .70, .15), (.88, .68, .14), (.20, .90, .14), (.44, .92, .15), (.68, .92, .14), (.90, .92, .12), (.36, .36, .12), (.64, .34, .12)],
  'tong':  [(.50, .34, .20), (.24, .42, .15), (.76, .40, .15), (.10, .62, .13), (.34, .60, .14), (.62, .62, .14), (.88, .58, .13), (.18, .86, .14), (.42, .88, .14), (.66, .90, .14), (.88, .86, .12), (.08, .32, .10), (.92, .28, .10)],
}
CANH = {
  'tc': 'Trung Chau, the central plains: gentle green-free sepia hills, terraced fields, a calm river, willows, distant blue-grey mountains',
  'dh': 'Dong Hoang, the wild eastern frontier: rugged rocky ridges, old pine forests, wooden palisades, wind-bent trees',
  'nt': 'Nam Trach, the southern marshes: misty lakes and reed beds, bamboo groves, wooden boardwalks over water, soft humid haze',
  'tl': 'Tay Linh, the western highlands: tall barren stone cliffs, terraced stone ledges, sparse junipers, dry wind and dust',
  'bn': 'Bac Nhac, the northern peaks: snowy mountains, frozen streams, dark firs, heavy snow on the rocks',
  'chinh': 'a righteous immortal sect high in the clouds: steep sacred peaks, waterfalls, floating rocks, pines, bright clean mist',
  'ma': 'a demonic cult stronghold: jagged black cliffs, dead twisted trees, blood-red sky glow, gloomy purple-grey fog, bones',
}
NHA = {   # kiểu nhà theo bộ
  'tc': 'classic central-plains architecture: grey-tiled curved roofs, white-plastered walls, red-brown wooden pillars',
  'dh': 'rough frontier architecture: dark timber and logs, bark-shingle roofs, stone footings, hide banners',
  'nt': 'southern marsh architecture: bamboo and thatch, raised on stilts, woven reed walls, upturned light roofs',
  'tl': 'western highland architecture: thick rammed-earth and stone walls, flat roofs with small upturned eaves, prayer-flag poles',
  'bn': 'northern snow architecture: steep heavy roofs covered with snow, thick log walls, stone chimneys, icicles',
  'chinh': 'grand immortal-sect architecture: golden-brown glazed tile roofs, white jade terraces, vermilion pillars, elegant upturned eaves',
  'ma': 'demonic-cult architecture: black tiles, spiked ridges, bone ornaments, dark red lanterns, skull carvings, iron chains',
}
CT = {   # công trình (khoá việc ở game -> mô tả)
  'inn': 'an inn (two-storey wooden lodging with a hanging lantern and a cloth sign)', 'tea': 'a tea house with an open front, tables and teapots',
  'tuu': 'a wine tavern with stacked wine jars and a hanging wine flag', 'board': 'a bounty notice board with many paper notices under a small roof',
  'taphoa': 'a general store with goods on shelves at the open front', 'laibuon': 'a merchant caravan stall with crates, sacks and a cart',
  'tram': 'a relay post station with a stable and a horse hitching rail', 'camdo': 'a pawn shop with a high counter and a big sign',
  'vay': 'a money house (bank) with a heavy door and a coin sign', 'shop': 'a cultivator market shop selling pills and talismans, banners',
  'doilt': 'a spirit-stone exchange with crystals displayed in front', 'ghost': 'a night ghost market of black tents and paper lanterns',
  'amhoi': 'a secret underground auction hall entrance with a heavy stone door', 'loidai': 'a fighting arena platform with weapon racks',
  'thuongcac': 'a bounty pavilion (two-storey) with plaques', 'quanphu': 'a government yamen office with drums at the gate',
  'truyen': 'a teleportation array: a round carved stone platform with rune rings and glowing spirit stones at its edge, a small gate',
  # tông môn
  'nghisu': 'the great council hall: the largest multi-tier palace hall of the sect', 'nhiemvu': 'the mission hall: a wide hall with notice boards',
  'tangkinh': 'the scripture library: a tall multi-storey book pagoda', 'tubao': 'the treasure pavilion: a three-storey storehouse with treasure chests',
  'danphong': 'the alchemy chamber: a hall with a giant bronze pill furnace', 'luyenkhi': 'the forge hall: a smithy with a big anvil and chimney',
  'lieuthuong': 'the healing hall: a quiet hall with herb racks and a medicine sign', 'tinhthat': 'the cultivation chambers: small stone meditation cells in a cliff',
  'dienvo': 'the martial training arena: a stone platform with a central pillar', 'linhdien': 'the spirit herb fields: terraced fields with a small shed',
  'linhthu': 'the spirit-beast peak: a rocky crag with a cave and a beast pen', 'sonmon': 'the mountain gate: a grand stone gateway arch with a plaque',
  'truyen_tong': 'a teleportation array: a round carved stone platform with rune rings and glowing spirit stones, a small sect gate behind it',
  'huyettri': 'a blood pool: a dark red pond with a stone altar', 'luyenhon': 'a soul-refining hall with hanging soul banners',
}
CAM = ('VIEW (identical for every building): strict FRONT VIEW, eye level only slightly above the ground, the main facade parallel to the picture plane, '
       'symmetric, not rotated, no corner view, no top-down view. NO ground base, NO platform, NO plinth under it: the bottom of the building ends in a straight horizontal line.')
NET = 'STYLE: exactly the drawing style of the sample images (crops of the game world map): confident brown-black ink outlines, fine ink hatching, light sepia wash, same line weight for all buildings.'
BANG = ['#3d2c1d', '#56422c', '#6c5439', '#816747', '#977955', '#ad8c60', '#c09c6b', '#cda979', '#d7b587', '#e0c198']
MAUSAC = ('COLORS: use ONLY the palette of the map samples: ' + ', '.join(BANG) + ', with only tiny accents of muted grey-blue #8e9a9b and dull olive-brown #7d7550. '
          'The lightest color is aged paper cream #e0c198, NO pure white. NO green anywhere: trees and grass are dark brown-olive #56422c / #6c5439; water is pale grey-cream.')
MAUSAC_MA = MAUSAC.replace('with only tiny accents', 'darker overall (use mostly the dark half of the palette), with dull blood-red #6e2a22 and dusk plum #4a3440 accents and only tiny accents')
THEM = '. Every gap inside and around the building shows the same flat green background; NO scenery, NO ground, NO base, NO text.'
MAU_NEN = ['src/assets-goc/dia-diem-roi/mau/canh-mau-0.png', 'src/assets-goc/dia-diem-roi/mau/canh-mau-1.png', 'src/assets-goc/dia-diem-roi/mau/canh-mau-2.png']
MAU = ['src/assets-goc/dia-diem-roi/mau/thanh-0.png', 'src/assets-goc/dia-diem-roi/mau/tutran-3.png', 'src/assets-goc/dia-diem-roi/mau/tong-0.png']

def phac(bo, bc):
    """Bản phác: trời nhạt, núi xa, các bệ đất bằng sáng ở đúng SLOT (để Qwen vẽ lại giữ nguyên chỗ)."""
    rnd = random.Random(bo + bc); im = Image.new('RGB', (W, H), (215, 181, 135)); d = ImageDraw.Draw(im)
    ma = bo == 'ma'
    sky = (86, 66, 52) if ma else (224, 193, 152)
    for y in range(H): d.line([(0, y), (W, y)], fill=tuple(int(s + (g - s) * y / H) for s, g in zip(sky, (192, 156, 107) if not ma else (61, 44, 29))))
    for k in range(3):   # ba lớp núi xa -> gần
        col = [(205, 169, 121), (173, 140, 96), (129, 103, 71)][k] if not ma else [(86, 66, 44), (69, 52, 40), (50, 38, 30)][k]
        y0 = H * (0.30 + k * 0.12); pts = [(0, H)]
        x = 0
        while x <= W: pts.append((x, y0 - rnd.random() * H * (0.16 - k * 0.03))); x += rnd.randint(60, 160)
        pts += [(W, H)]; d.polygon(pts, fill=col)
    for (sx, sy, sw) in SLOT[bc]:   # gờ đất bằng nhìn chính diện: mặt trên là một dải mỏng nằm ngang, dưới là vách đá / kè
        x0, x1, y = (sx - sw / 2) * W, (sx + sw / 2) * W, sy * H; th = sw * W * 0.05
        top = (224, 193, 152) if not ma else (129, 103, 71); side = (108, 84, 57) if not ma else (61, 44, 29)
        d.polygon([(x0 - th, y), (x1 + th, y), (x1 + th * 0.6, y + th * 3), (x0 - th * 0.6, y + th * 3)], fill=side)
        d.rectangle((x0 - th, y - th * 0.35, x1 + th, y), fill=top)
    d.rectangle((0, 0, W, int(H * 0.17)), fill=sky)   # dải trên cùng: trời trống (chừa danh sách NPC)
    return im.filter(ImageFilter.GaussianBlur(1.2))

def nan_mod():   # nan_mau của tools/dia-diem-roi.py (chặn xanh lá, chặn độ sáng tới màu giấy)
    import types; src = open('tools/dia-diem-roi.py', encoding='utf-8').read(); a = src.index('SANG_MAX'); b = src.index('\n', a); c = src.index('def nan_mau'); e = src.index('\nif A[0]', c)
    m = types.ModuleType('nm'); exec('import numpy as np\nfrom PIL import Image\n' + src[a:b] + '\n' + src[c:e], m.__dict__); return m
A = sys.argv[1:]
if A[0] == 'nen':
    bo, bc = A[1], A[2]; m = nap('m', 'tools/quan-ve.py'); lo = nap('lo', 'tools/quan-ve-lo.py'); dd = nan_mod()
    p = OD + f'nen-{bo}-{bc}-phac.png'; phac(bo, bc).save(p); lo.up(p)
    for f in MAU_NEN: lo.up(f)
    P = ('Image 1 is a rough layout sketch. Repaint it into ONE finished background painting for a Chinese fantasy (xianxia) game location screen, '
         'wide landscape, in EXACTLY the hand-drawn style and colors of images 2 to 4 (crops of the same game world map: brown-black ink outlines, ink hatching on mountains and trees, sepia wash on aged cream paper): ' + CANH[bo] + '. ' + (MAUSAC_MA if bo == 'ma' else MAUSAC) + ' '
         'VIEW: strict FRONT VIEW like a 2D side-view game backdrop or a theatre stage, horizon high, layers of mountains one behind another, NO bird-eye perspective. '
         'KEEP the layout exactly: every light horizontal ledge in the sketch stays a level terrace at the same height and width: a flat earthen terrace top with sparse grass, held by a low rough dry-stone retaining wall below it, slightly irregular natural outline (every terrace in the sketch must be kept, the upper ones too); it stays EMPTY; between and below the terraces: grassy slopes, rocks, trees and winding paths painted with detail, never a flat dark mass '
         '(buildings will be placed on them later); connect ledges with small paths and stairways. '
         'The top band of the picture is open sky and mist only, nothing tall there. '
         'NO buildings, NO houses, NO people, NO text, NO frame. Soft depth: far mountains pale, near rocks darker.')
    mk = OD + 'mask-nen.png'; Image.new('L', (W, H), int(255 * float(os.environ.get('MANH', 0.86)))).save(mk); lo.up(mk)   # vẽ lại ~86%: giữ chắc vị trí các gờ trong phác
    w = m.wf(os.path.basename(p), P, 7 + len(bo + bc) + int(os.environ.get('SEED', 0)), f'canh-{bo}-{bc}', img2=os.path.basename(MAU_NEN[0]), res=W)
    for i, f in enumerate(MAU_NEN[1:]):
        kk = str(40 + i); w[kk] = {'class_type': 'LoadImage', 'inputs': {'image': os.path.basename(f)}, '_meta': {'title': f'Mẫu {i + 3}'}}
        w['8']['inputs'][f'images.image_{i + 3}'] = [kk, 0]
    ra = OD + f'nen-{bo}-{bc}.png'; lo.chay(w, ra); dd.nan_mau(Image.open(ra).convert('RGB')).save(ra); print('nền', bo, bc, 'xong', flush=True)
elif A[0] == 'ct':
    bo = A[1]; ks = A[2:] or list(CT); m = nap('m', 'tools/quan-ve.py'); lo = nap('lo', 'tools/quan-ve-lo.py'); hr = nap('hr', 'tools/hinh-roi.py')
    xanh = OD + 'xanh.png'; Image.new('RGB', (1024, 1024), (0, 255, 0)).save(xanh); lo.up(xanh)
    for f in MAU: lo.up(f)
    for k in ks:
        ra = OD + f'ct-{bo}-{k}.png'
        if os.path.exists(ra) and not os.environ.get('VE_LAI'): continue
        P = ('Image 1 is a blank flat green canvas. The other images are style samples of an antique hand-painted Chinese fantasy map. '
             'On the green canvas paint ONE single isolated building for a game location screen: ' + CT[k] + ', in ' + NHA[bo] + '. '
             'The building is drawn large, about 70% of the canvas width, fully inside the canvas with a clear green margin on every side. '
             + CAM + ' ' + NET + ' ' + (MAUSAC_MA if bo == 'ma' else MAUSAC) + THEM)
        w = m.wf('xanh.png', P, 300 + sum(map(ord, bo + k)) + int(os.environ.get('SEED', 0)), f'ct-{bo}-{k}', img2=os.path.basename(MAU[0]), res=1024)
        for i, f in enumerate(MAU[1:]):
            kk = str(40 + i); w[kk] = {'class_type': 'LoadImage', 'inputs': {'image': os.path.basename(f)}, '_meta': {'title': f'Mẫu {i + 3}'}}
            w['8']['inputs'][f'images.image_{i + 3}'] = [kk, 0]
        xr = OD + f'ct-{bo}-{k}-xanh.png'; lo.chay(w, xr)
        nan_mod().nan_mau(hr.cat_sat(hr.tach_xanh(Image.open(xr)))).save(ra); print('công trình', bo, k, 'xong', flush=True)
elif A[0] == 'xuat':   # -> src/assets/ui/cn-nen-<bộ>-<bố cục>.webp, cn-<bộ>-<khoá>.webp
    import glob
    for f in glob.glob(OD + 'nen-*.png'):
        if f.endswith('-phac.png'): continue
        b = os.path.basename(f)[4:-4]; Image.open(f).convert('RGB').resize((1536, 864), Image.LANCZOS).save(f'src/assets/ui/cn-nen-{b}.webp', 'WEBP', quality=80)
    n = 0
    for f in glob.glob(OD + 'ct-*.png'):
        if f.endswith('-xanh.png'): continue
        b = os.path.basename(f)[3:-4]; im = Image.open(f).convert('RGBA'); bb = im.getchannel('A').point(lambda v: 255 if v > 24 else 0).getbbox()
        if not bb: continue
        im = im.crop(bb)
        if im.width > 420: im = im.resize((420, round(im.height * 420 / im.width)), Image.LANCZOS)
        im.save(f'src/assets/ui/cn-{b}.webp', 'WEBP', quality=82); n += 1
    print('xuất', n, 'công trình')
