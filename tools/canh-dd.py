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
  'chinh': 'grand immortal-sect architecture: golden-brown glazed tile roofs, cream-beige stone terraces, vermilion pillars, elegant upturned eaves',
  'ma': 'demonic-cult architecture: black tiles, spiked ridges, bone ornaments, dark red lanterns, skull carvings, iron chains',
}
CT = {   # công trình (khoá việc ở game -> mô tả cụ thể): DÁNG riêng + đồ vật nói rõ công dụng; việc của tu sĩ / tông môn có chi tiết tiên hiệp cụ thể
  # ---- phàm nhân (đời thường) ----
  'inn': ('an inn for travellers: a TALL NARROW three-storey timber lodging, a wooden balcony on every floor with bedding quilts airing over the rails, '
          'a row of red paper lanterns under the eaves, a long vertical cloth banner beside the door, a horse tied at the entrance'),
  'tea': ('a tea house: a LOW wide open-front pavilion with no front wall, inside square tables with teapots and cups, bamboo blinds rolled up, '
          'a small charcoal stove with a steaming kettle by the entrance, a flag with a big teacup drawn on it'),
  'tuu': ('a wine tavern: a squat one-storey house, a very tall bamboo pole flying a long narrow wine flag, dozens of round clay wine jars stacked '
          'in pyramids beside the door, a drunk man asleep on a bench'),
  'board': ('a public bounty notice board: NOT a house, a free-standing long wooden wall with a small double tiled roof on top, '
            'completely covered with overlapping paper notices and wanted posters with portraits, a lantern on a post at each end'),
  'taphoa': ('a village general store: a small single-storey shop whose whole front is an open counter, baskets, gourds, straw hats, ropes and cloth bolts '
             'hanging from the eaves, sacks of rice and jars on the ground'),
  'laibuon': ('a travelling merchant yard: NOT a house, two striped canvas tents with crates, bales of silk and sacks piled high, '
              'a heavily loaded ox cart and a camel, a merchant flag on a pole'),
  'tram': ('a relay post station: a long low wooden stable with open horse stalls and hay, a hitching rail with two saddled horses, '
           'a tall signal post with a triangular flag and a small drum'),
  'camdo': ('a pawn shop: a narrow two-storey brick shop with a very high counter window behind thick wooden bars, '
            'a huge signboard with a single big character, pawned items (vases, a sword, a fur coat) hanging inside'),
  'vay': ('a money house: a squat square stone building like a vault, a thick iron-studded double door, two iron-bound strongboxes at the steps, '
          'a giant round copper coin with a square hole mounted above the door'),
  'quanphu': ('a county government office: a formal gate building in a walled courtyard, two big leather war drums on wooden stands outside, '
              'a pair of stone lions at the steps, a black plaque with gold characters'),
  # ---- của tu sĩ (tiên hiệp, cụ thể) ----
  'shop': ('a cultivators market shop: a two-storey pavilion with a round moon-gate entrance, yellow paper talismans with red runes hanging under the eaves, '
           'its shop sign is a GIANT golden treasure gourd FLOATING above the roof and breathing out curling clouds, four small jade treasure boxes floating around it'),
  'doilt': ('a spirit-stone exchange: a round two-storey stone tower, on its roof a GIANT faceted spirit crystal hovering in mid-air and shedding soft light, '
            'piles of smaller spirit crystals in baskets on the steps, a balance scale on the counter, rune circles carved on the walls'),
  'ghost': ('a night ghost market: NOT a house, a crooked gate made of dead twisted trees hung with bone-white paper lanterns, '
            'behind it a few black cloth stalls, pale blue ghost-fire wisps drifting in the air, masked hooded figures standing at the stalls'),
  'amhoi': ('a secret underground auction house: a massive black stone gate carved straight into a rock outcrop, two masked guardian statues holding spears, '
            'faint purple runes glowing on the doors, a single red lantern and an auction gavel symbol carved above the door'),
  'loidai': ('a challenge arena: NOT a house, a high square stone fighting platform raised on steps, four corner pillars linked by heavy chains, '
             'a huge bronze gong on a frame, weapon racks with swords and spears, cracks and scorch marks on the platform from past duels'),
  'thuongcac': ('a cultivators bounty pavilion: a slim four-storey tower, every storey hung with rows of glowing jade token plaques (bounties), '
                'a bronze bell under each eave, a bounty scroll of a monster unrolled on a board at the door'),
  'truyen': ('a teleportation array: NOT a house, a wide round carved stone platform with three concentric rings of runes, eight short stone pillars around it '
             'each topped with a glowing spirit stone, a column of light rising from the center into the sky'),
  # ---- tông môn (tiên hiệp, cụ thể) ----
  'sonmon': ('the sect mountain gate: a towering three-span white stone archway (paifang) with a huge plaque on top, two stone qilin guardians at its feet, '
             'a long stone stairway starting behind it, curling clouds wrapping the bottom of the pillars, two disciples in robes guarding it'),
  'nghisu': ('the great council hall: the largest and grandest palace of the sect, double-eave golden-brown glazed roofs with dragon ornaments on the ridge, '
             'built on top of a HUGE FLOATING ROCK ISLAND hanging in the sky (deep jagged rock underneath with hanging roots, nothing below it but clouds), two waterfalls flowing UPWARD into the sky beside it, two small floating islands with little pagodas joined to it by iron chains'),
  'nhiemvu': ('the sect mission hall: a wide two-storey hall whose whole front wall is a huge board of hanging jade mission tokens and paper task slips, '
              'disciples crowding in front to take tasks, a bronze bell tower on one side'),
  'tangkinh': ('the scripture library: a very tall slender seven-storey octagonal pagoda, scroll racks and bamboo books visible through round windows, '
               'a few glowing scriptures and jade slips floating around its spire'),
  'tubao': ('the treasure pavilion: a three-storey square treasury with heavy doors, open chests of gold and jade at the entrance, '
            'a giant treasure (an ancient sword, a bronze mirror and a gourd) FLOATING and slowly turning above its roof'),
  'danphong': ('the alchemy chamber: a wide hall at the back, and in the courtyard in front a big three-legged bronze pill furnace FLOATING above a rune circle on the ground, '
               'flames burning under it in mid-air, smoke curling up, a few pills orbiting it, herb racks beside the hall'),
  'luyenkhi': ('the artifact forge: a rugged stone smithy with a tall brick chimney spewing sparks, a giant anvil with a glowing red-hot blade, '
               'a water quench trough, and several newly made flying swords hanging point-down in the air above it'),
  'lieuthuong': ('the healing hall: a quiet courtyard house with white walls, a small pond with glowing lotus flowers in front, '
                 'herb baskets and hanging medicine gourds, a wooden sign with a medicine-bowl symbol, an injured disciple on a stretcher at the door'),
  'tinhthat': ('the cultivation chambers: a row of small stone meditation caves carved into a cliff face, each with a round stone door sealed by a glowing talisman, '
               'a stick of incense smoking before each door, a disciple meditating cross-legged on a rock in front'),
  'dienvo': ('the martial training ground: NOT a house, a big round paved stone plaza with a tall sword-shaped monument in the middle, '
             'wooden training dummies, weapon racks, two disciples sparring with swords'),
  'linhdien': ('the spirit herb fields: NOT a house, stepped little terraces of spirit herbs glowing faintly, a tiny spirit spring with mist, '
               'a thatched tool shed, a scarecrow made of a talisman pole'),
  'linhthu': ('the spirit-beast peak: a jagged rocky crag with a big cave mouth, a giant horned beast skull mounted above the cave, '
              'an iron cage and a feeding trough, a white crane standing on the rocks and a young qilin peeking from the cave'),
  'huyettri': ('a blood pool: NOT a house, a dark red bubbling pond in a ring of black stone pillars bound with chains, '
               'a skull altar at its edge, red mist rising, bones on the ground'),
  'luyenhon': ('a soul-refining hall: ONE solid black four-storey pagoda standing on a black rock, behind it a GIANT RING of twelve tattered beige soul banners '
               'floating in a perfect circle like a halo, pale ghost-fire flames at its foot, a bronze bell at the door'),
}
CAM = ('VIEW (identical for every building): strict FRONT VIEW, eye level only slightly above the ground, the main facade parallel to the picture plane, '
       'symmetric, not rotated, no corner view, no top-down view. NO ground base, NO platform, NO plinth under it: the bottom of the building ends in a straight horizontal line.')
NET = 'STYLE: exactly the drawing style of the sample images (crops of the game world map): confident brown-black ink outlines, fine ink hatching, light sepia wash, same line weight for all buildings.'
BANG = ['#3d2c1d', '#56422c', '#6c5439', '#816747', '#977955', '#ad8c60', '#c09c6b', '#cda979', '#d7b587', '#e0c198']
MAUSAC = ('COLORS: use ONLY the palette of the map samples: ' + ', '.join(BANG) + ', with only tiny accents of muted grey-blue #8e9a9b and dull olive-brown #7d7550. '
          'DOMINANT TONE: warm yellow-beige and golden-tan everywhere (walls are beige/tan, marble and stone are cream-beige, cloth is ochre). The lightest color is paper cream #e0c198: NO white, NO light grey, NO grey-white anywhere. NO green anywhere: trees and grass are dark brown-olive #56422c / #6c5439; water is pale grey-cream.')
MAUSAC_MA = MAUSAC.replace('with only tiny accents', 'darker overall (use mostly the dark half of the palette), with dull blood-red #6e2a22 and dusk plum #4a3440 accents and only tiny accents')
# công trình: KHÔNG cũ kỹ. Nét mực như bản đồ nhưng nhà mới tinh, lộng lẫy; tu sĩ / tông môn có ánh sáng huyền ảo (người dùng 2026-11-30)
NET_CT = ('STYLE: FLAT 2D ink illustration exactly like the map samples: confident clean brown-black ink outlines, flat color fills from the map palette, '
          'only light ink hatching for shadow, NO 3D rendering, NO gloss, NO gradients, NO realistic lighting. The building is in PERFECT condition: intact, '
          'tidy and elegant, finely carved eaves, brackets and ridge ornaments drawn with crisp lines; NOT old, NOT ruined, NOT weathered, no cracks, no torn cloth.')
MAU_CT = MAUSAC
MAU_CT_MA = MAUSAC_MA
HUYEN = ('MAGIC (drawn as flat ink line-art, not glowing 3D light): its floating parts stay floating, surrounded by ink-drawn halo rings, rune circles drawn as fine lines, '
         'curling outlined scroll clouds and small flame-like aura strokes, like an illustrated xianxia scroll. ')
TU = {'shop', 'doilt', 'ghost', 'amhoi', 'loidai', 'thuongcac', 'truyen', 'sonmon', 'nghisu', 'nhiemvu', 'tangkinh', 'tubao', 'danphong', 'luyenkhi',
      'lieuthuong', 'tinhthat', 'dienvo', 'linhdien', 'linhthu', 'huyettri', 'luyenhon'}
THEM = '. Every gap inside and around the building shows the same flat green background; NO scenery, NO ground, NO base, NO text.'
MAU_NEN = ['src/assets-goc/dia-diem-roi/mau/canh-mau-0.webp', 'src/assets-goc/dia-diem-roi/mau/canh-mau-1.webp', 'src/assets-goc/dia-diem-roi/mau/canh-mau-2.webp']
MAU = ['src/assets-goc/dia-diem-roi/mau/thanh-0.webp', 'src/assets-goc/dia-diem-roi/mau/tutran-3.webp', 'src/assets-goc/dia-diem-roi/mau/tong-0.webp']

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
    if bc == 'tong':   # tông môn: mỗi chỗ là đỉnh phẳng của một đảo đá lơ lửng / ngọn núi cột, dưới là biển mây
        cl = (224, 193, 152) if not ma else (96, 76, 80)
        d.rectangle((0, int(H * 0.72), W, H), fill=cl)   # biển mây
        for (sx, sy, sw) in SLOT[bc]:
            x0, x1, y = (sx - sw / 2) * W, (sx + sw / 2) * W, sy * H; cx = (x0 + x1) / 2; th = sw * W * 0.06
            rock = (150, 118, 80) if not ma else (58, 44, 44); top = (215, 181, 135) if not ma else (110, 88, 84)
            cot = sy < 0.5 and rnd.random() < 0.5   # vài chỗ cao là ngọn núi cột đứng từ biển mây, còn lại là đảo lơ lửng
            if cot: d.polygon([(x0, y), (x1, y), (x1 - th, H * 0.80), (x0 + th, H * 0.80)], fill=rock)
            else: d.polygon([(x0, y), (x1, y), (x1 - sw * W * 0.18, y + sw * W * 0.30), (cx, y + sw * W * 0.48), (x0 + sw * W * 0.18, y + sw * W * 0.30)], fill=rock)
            d.rectangle((x0, y - th * 0.4, x1, y), fill=top)
            for k in range(2):   # dải mây vắt ngang thân đảo
                yy = y + sw * W * (0.12 + 0.14 * k); d.ellipse((x0 - sw * W * 0.15, yy, x1 + sw * W * 0.15, yy + th * 1.4), fill=cl)
        d.rectangle((0, 0, W, int(H * 0.17)), fill=sky); return im.filter(ImageFilter.GaussianBlur(1.2))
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
def be_hoa(im):   # trắng, xám trắng, xám nhạt (ít sắc) -> vàng be theo độ sáng (người dùng 2026-11-30: tông vàng be, tránh trắng / xám trắng)
    a = np.asarray(im.convert('RGBA')).astype(np.float32); rgb = a[..., :3]; mx = rgb.max(2); mn = rgb.min(2); sat = (mx - mn) / np.maximum(mx, 1)
    L = rgb.mean(2); w = (np.clip((0.22 - sat) / 0.22, 0, 1) * np.clip((L - 90) / 60, 0, 1))[..., None]
    be = np.array([215, 181, 135], np.float32) * (L / 190.0)[..., None]
    a[..., :3] = rgb * (1 - w * 0.85) + np.clip(be, 0, 224) * (w * 0.85)
    return Image.fromarray(a.clip(0, 255).astype(np.uint8), 'RGBA')
def khu_la(im):   # công trình: chỉ khử xanh lá (kênh xanh <= đỏ, lam), giữ độ sáng và độ rực
    a = np.asarray(im.convert('RGBA')).astype(np.float32); a[..., 1] = np.minimum(a[..., 1], np.maximum(a[..., 0], a[..., 2]) * 0.98)
    return Image.fromarray(a.clip(0, 255).astype(np.uint8), 'RGBA')
A = sys.argv[1:]
if A[0] == 'nen':
    bo, bc = A[1], A[2]; m = nap('m', 'tools/quan-ve.py'); lo = nap('lo', 'tools/quan-ve-lo.py'); dd = nan_mod()
    p = OD + f'nen-{bo}-{bc}-phac.png'; phac(bo, bc).save(p); lo.up(p)
    for f in MAU_NEN: lo.up(f)
    P = ('Image 1 is a rough layout sketch. Repaint it into ONE finished background painting for a Chinese fantasy (xianxia) game location screen, '
         'wide landscape, in EXACTLY the hand-drawn style and colors of images 2 to 4 (crops of the same game world map: brown-black ink outlines, ink hatching on mountains and trees, sepia wash on aged cream paper): ' + CANH[bo] + '. ' + (MAUSAC_MA if bo == 'ma' else MAUSAC) + ' '
         'VIEW: strict FRONT VIEW like a 2D side-view game backdrop or a theatre stage, horizon high, layers of mountains one behind another, NO bird-eye perspective. '
         + ('HIGH ABOVE THE CLOUDS: every light flat top in the sketch is the flat SUMMIT of a small FLOATING ROCK ISLAND (with hanging roots and broken rock underneath) or of a tall slender PILLAR MOUNTAIN rising from a sea of clouds, '
            'keep each one at the same place and width, its summit flat and EMPTY (buildings are added later); a sea of clouds fills the bottom, curling ink LINE-ART scroll clouds (outlined curls with cream fill, not soft mist) drift between the islands, '
            'many tall misty peaks in the distance, a few waterfalls falling from the islands into the clouds, chain bridges or stairways linking some islands. NO terraces, NO stone retaining walls. '
            if bc == 'tong' else '')
         + ('' if bc == 'tong' else 'KEEP the layout exactly: every light horizontal ledge in the sketch stays a level terrace at the same height and width: a flat earthen terrace top with sparse grass, held by a low rough dry-stone retaining wall below it, slightly irregular natural outline (every terrace in the sketch must be kept, the upper ones too); it stays EMPTY; between and below the terraces: grassy slopes, rocks, trees and winding paths painted with detail, never a flat dark mass '
         '(buildings will be placed on them later); connect ledges with small paths and stairways. ')
         + 'The top band of the picture is open sky and mist only, nothing tall there. '
         'NO buildings, NO houses, NO people, NO text, NO frame. Soft depth: far mountains pale, near rocks darker.')
    mk = OD + 'mask-nen.png'; Image.new('L', (W, H), int(255 * float(os.environ.get('MANH', 0.86)))).save(mk); lo.up(mk)   # vẽ lại ~86%: giữ chắc vị trí các gờ trong phác
    rs = int(os.environ.get('RES', W)); nm = int(os.environ.get('SO_MAU', 3))   # tông môn từng làm ComfyUI tắt ở khổ 1536: thử khổ nhỏ hơn, ít mẫu hơn
    w = m.wf(os.path.basename(p), P, 7 + len(bo + bc) + int(os.environ.get('SEED', 0)), f'canh-{bo}-{bc}', img2=os.path.basename(MAU_NEN[0]), res=rs)
    for i, f in enumerate(MAU_NEN[1:nm]):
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
        ph = 'work/canh-dd/phac/' + k + '.png'
        if not os.path.exists(ph): ph = 'src/assets-goc/canh-dd/phac/' + k + '.webp'   # bản phác lưu trong git
        co_phac = os.path.exists(ph)
        if co_phac: lo.up(ph)
        if co_phac:
            P = ('Image 1 is a rough flat-color layout SKETCH on a green background. Repaint the sketched object into ONE finished detailed building illustration '
                 'for a game location screen, keeping EXACTLY the same composition, silhouette, proportions and position of every part of the sketch; '
                 'parts that float in the air in the sketch stay floating, detached and in the same place (this is a fantasy, physics does not apply); '
                 'replace the flat shapes with real architecture, rock, chains, crystals, lights and ornaments. The other images are style samples of the game map (only for the ink line style). '
                 'What it is: ' + CT[k] + ', in ' + NHA[bo] + '. ')
        else:
            P = ('Image 1 is a blank flat green canvas. The other images are style samples of the game map (only for the ink line style). '
                 'On the green canvas paint ONE single isolated building for a game location screen: ' + CT[k] + ', in ' + NHA[bo] + '. '
                 'The building is drawn large, about 70% of the canvas width, fully inside the canvas with a clear green margin on every side. ')
        P += CAM + ' ' + NET_CT + ' ' + (HUYEN if k in TU else '') + (MAU_CT_MA if bo == 'ma' else MAU_CT) + THEM
        w = m.wf(os.path.basename(ph) if co_phac else 'xanh.png', P, 300 + sum(map(ord, bo + k)) + int(os.environ.get('SEED', 0)), f'ct-{bo}-{k}', img2=os.path.basename(MAU[0]), res=1024)
        for i, f in enumerate(MAU[1:]):
            kk = str(40 + i); w[kk] = {'class_type': 'LoadImage', 'inputs': {'image': os.path.basename(f)}, '_meta': {'title': f'Mẫu {i + 3}'}}
            w['8']['inputs'][f'images.image_{i + 3}'] = [kk, 0]
        xr = OD + f'ct-{bo}-{k}-xanh.png'; lo.chay(w, xr)
        be_hoa(nan_mod().nan_mau(hr.cat_sat(hr.tach_xanh(Image.open(xr))))).save(ra); print('công trình', bo, k, 'xong', flush=True)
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
