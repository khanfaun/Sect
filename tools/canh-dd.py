# Cảnh bên trong địa điểm (người dùng 2026-11-30): nền tranh 16:9 + công trình rời đặt lên các BỆ ĐẤT BẰNG cố định.
#   - Nền vẽ từ bản phác (phac): núi xa, các bệ đá / thềm đất bằng ở đúng chỗ SLOT, 18% trên cùng để trống (chừa dải NPC).
#     Qwen vẽ lại theo phác nên bệ nằm đúng chỗ -> biết chắc toạ độ đặt công trình (không lơ lửng).
#   - Công trình vẽ trên nền xanh, tách nền trước, khử xanh sau (tools/hinh-roi.py), cùng góc nhìn chính diện hơi từ trên.
#   - Bộ theo đại khu vực (BO: tc Trung Châu, dh Đông Hoang, nt Nam Trạch, tl Tây Lĩnh, bn Bắc Nhạc); tông môn: chinh / ma.
#   python tools/canh-dd.py nen <bộ> <bố cục: tran|thanh|tong>   -> work/canh-dd/nen-<bộ>-<bố cục>.png (+ -phac.png)
#   LIEN=1 python tools/canh-dd.py nen ...   kiểu mới: phong cảnh liền mạch theo ảnh mẫu mau-lien-tong.webp (sương, thác, cầu, không người; tông môn có ánh ngọc)
#   python tools/canh-dd.py ct <bộ> [khoá…]                        -> work/canh-dd/ct-<bộ>-<khoá>.png
#   python tools/canh-dd.py xuat                                   -> src/assets/ui/cn-*.webp
import sys, os, json, math, importlib.util, random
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
# bố cục DỌC cho điện thoại (người dùng 2026-12-08), khung 2:3; cùng thứ tự chỗ như SLOT (khớp CN_SLOT_DOC trong src/react/canh/CanhNoi.jsx)
SLOT_DOC = {
  'tran':  [(.50, .30, .42), (.22, .47, .34), (.78, .47, .34), (.17, .66, .30), (.50, .68, .30), (.83, .66, .30), (.50, .88, .32), (.17, .24, .26), (.83, .24, .26)],
  'thanh': [(.50, .27, .40), (.20, .41, .32), (.80, .41, .32), (.17, .57, .30), (.50, .56, .30), (.83, .57, .30), (.17, .73, .30), (.50, .74, .30), (.83, .73, .30), (.28, .91, .30), (.72, .91, .30), (.15, .21, .24), (.85, .21, .24)],
  'tong':  [(.50, .25, .40), (.22, .39, .32), (.78, .39, .32), (.17, .56, .30), (.50, .55, .30), (.83, .56, .30), (.83, .90, .26), (.17, .73, .28), (.50, .90, .30), (.83, .73, .28), (.17, .90, .26), (.14, .19, .24), (.86, .19, .24)],
}
DOC = os.environ.get('DOC') == '1'   # vẽ bản dọc: nen-<bộ>-<bố cục>-doc.png
if DOC: W, H = 1024, 1536; SLOT = SLOT_DOC
TREN = .10 if DOC else .17   # dải trời trống trên cùng (chừa danh sách NPC)
CANH = {
  'tc': 'Trung Chau, the central plains: gentle green-free sepia hills, terraced fields, a calm river, willows, distant blue-grey mountains',
  'dh': 'Dong Hoang, the wild eastern frontier: rugged rocky ridges, old pine forests, wooden palisades, wind-bent trees',
  'nt': 'Nam Trach, the southern marshes: misty lakes and reed beds, bamboo groves, wooden boardwalks over water, soft humid haze',
  'tl': 'Tay Linh, the western highlands: tall barren stone cliffs, terraced stone ledges, sparse junipers, dry wind and dust',
  'bn': 'Bac Nhac, the northern peaks: snowy mountains, frozen streams, dark firs, heavy snow on the rocks',
  'chinh': 'a righteous immortal sect high in the clouds: steep sacred peaks, waterfalls, floating rocks, pines, warm beige clouds',
  'ma': 'a demonic cult stronghold: jagged black cliffs, dead twisted trees, blood-red sky glow, gloomy purple-grey fog, bones',
}
NHA = {   # kiểu nhà theo bộ
  'tc': 'classic central-plains architecture: dark-brown tiled curved roofs, warm beige plastered walls, red-brown wooden pillars, carved lattice windows and wooden bracket sets',
  'dh': 'sturdy frontier architecture: neat dark timber and logs, shingle roofs, stone footings',
  'nt': 'southern marsh architecture: neat new bamboo and trimmed golden thatch, raised on stilts, tidy woven reed walls, upturned light roofs',
  'tl': 'western highland architecture: thick rammed-earth and stone walls, tiled roofs with small upturned eaves and round bronze finials (no flags, no crosses)',
  'bn': 'northern snow architecture: very steep heavy dark-brown roofs edged with a thick band of cream-beige snow, thick log walls, stone chimneys',
  'chinh': 'grand immortal-sect architecture: golden-brown glazed tile roofs, cream-beige stone terraces, vermilion pillars, elegant upturned eaves, carved gold-trimmed lattice windows, painted beams and bracket sets, red lanterns and little bronze bells under the eaves',
  'ma': 'demonic-cult architecture: black tiles, spiked ridges, bone ornaments, dark red lanterns, skull carvings, iron chains',
}
VUNG = {   # sắc thái vùng cho thứ không phải nhà
  'dh': 'Regional accent: dark timber and rope. ', 'nt': 'Regional accent: bamboo and woven reed. ', 'tl': 'Regional accent: ochre sandstone and bronze fittings. ',
  'bn': 'Regional accent: thick logs, fur and thin cream-beige snow edges. ', 'ma': 'Demonic accent: dark iron, thorns, skull carvings, dark red details. ',
}
CT = {   # công trình (khoá việc ở game -> mô tả cụ thể): DÁNG riêng + đồ vật nói rõ công dụng; việc của tu sĩ / tông môn có chi tiết tiên hiệp cụ thể
  # ---- phàm nhân (đời thường) ----
  'inn': ('an inn for travellers: a TALL NARROW three-storey timber lodging, a wooden balcony on every floor with bedding quilts airing over the rails, '
          'a row of red paper lanterns under the eaves, a long vertical cloth banner beside the door, a horse tied at the entrance'),
  'tea': ('a tea house: a LOW wide open-front pavilion with no front wall, inside square tables with teapots and cups, bamboo blinds rolled up, '
          'a small charcoal stove with a steaming kettle by the entrance, one neat intact plain ochre flag on a pole'),
  'tuu': ('a wine tavern: a squat one-storey house, a very tall brown wooden pole flying one neat intact rectangular red wine flag, dozens of round clay wine jars stacked '
          'in pyramids beside the door, a wooden bench'),
  'board': ('a public bounty notice board: NOT a house, a free-standing long wooden wall with a small double tiled roof on top, '
            'completely covered with overlapping parchment notices: columns of vertical Chinese brush strokes and simple brush-drawn ink faces with ancient topknots (no photographs, no Latin letters), a lantern on a post at each end'),
  'taphoa': 'a village general store: a LOW wide single-storey shop whose whole front is an open counter piled with goods, straw hats, gourds and red cloth bags hanging in a row under the eaves, a tied rice sack with a clay jar on each side',
  'laibuon': 'a travelling merchant camp: NOT a house, TWO striped red-and-ochre canvas tents each topped by one small smooth straight-edged TRIANGULAR golden pennant, between them a two-wheeled cart piled high with wooden crates and rolled silk bales',
  'tram': 'a relay post station: a long low open wooden stable, saddled brown horses standing in its stalls behind a rail, a golden heap of hay, beside it a very tall signal post with a red triangular flag and a red drum at its foot',
  'camdo': 'a pawn shop: a TALL NARROW ochre-brown brick building with stepped gable top, a high counter window behind thick brass bars, a big diamond-shaped black lacquer sign with a gold knot emblem on the wall (no round red shape), a tall vertical hanging signboard on one side, pawned goods (a bronze vase on a chest, a sword) on the other side',
  'vay': 'a money house: a squat square stone vault with sloping walls, a GIANT round brass coin with a square hole mounted above a thick iron-studded double door, an iron-bound strongbox at each side',
  'quanphu': 'a county government office: a formal double-eave gate hall between two reddish plastered walls with tiled copings, a blank black plaque with gold rim above the door, a huge red war drum on a wooden stand at each side, a pair of stone lions at the door',
  # ---- của tu sĩ (tiên hiệp, cụ thể) ----
  'shop': 'a cultivators market shop: a LOW WIDE single-roof pavilion with a round moon-gate entrance closed by carved red-brown double doors with brass rings, yellow paper talismans hanging in a row under the eaves, its shop sign is a GIANT golden treasure gourd embossed with cloud and dragon patterns, boldly ink-outlined, with a red sash, FLOATING above the roof on a thick solid beige cloud, four red-brown treasure boxes with gold rims floating beside it',
  'doilt': 'a spirit-stone exchange: a two-storey pavilion, above its roof a GIANT faceted AMBER-GOLD spirit crystal floats in mid-air inside a thick solid bronze ring band, a wooden crate full of amber crystals at each side of the door',
  'ghost': 'a night ghost market: NOT a house, two huge dark-brown gnarled leafless trees bend together and their trunks touch at the top to form one arched gate, all branches firmly attached, ochre paper lanterns hang from the arch, a golden CRESCENT moon hangs under the arch, and inside the arch THREE dark wooden boats, each with a little plum-roofed market stall full of goods, FLOAT in the air; inside the arch there is nothing else, only the empty flat background: no city, no wall, no trees',
  'amhoi': 'a secret underground auction house: a GIANT STONE MASK of a guardian demon carved out of warm dark-brown rock (not grey), its wide open fanged mouth is the entrance with red double doors inside, narrow gold eyes, two horns; its forehead is a separate slab of rock with a gold crest FLOATING above, joined only by short iron chains; an ochre-brown stone statue of an armored Chinese temple guardian general facing the viewer with a spear at each side',
  'loidai': 'a challenge arena: NOT a house, a wide raised square fighting stage of ochre stone with a wooden deck and red steps standing on the ground line, four red-brown corner posts with bronze caps linked by iron chains, a huge bronze gong in a red frame in the middle, above it TWO GIANT crossed golden-bronze CHINESE JIAN swords with red tassels (narrow winged guards, NOT European cross-hilts) FLOAT in the air, blades pointing down, guards and hilts clearly visible at the top',
  'thuongcac': 'a cultivators bounty pavilion: a slim four-storey tower hung with rows of golden token plaques, and at each side a GIANT unrolled parchment scroll with wooden rollers FLOATS upright in the air, each scroll bearing an ink painting of a horned demon beast head',
  'truyen': 'a teleportation array: NOT a house, a low round two-step carved dais of warm golden-ochre stone (not grey) with six short golden-ochre stone pillars each topped by an amber crystal, above it a huge ARMILLARY SPHERE FLOATS in mid-air: three thick solid bronze rings engraved with runes nested at different angles, in its center a solid amber orb with a spiral pattern; nothing but empty background between the dais and the rings',
  # ---- tông môn (tiên hiệp, cụ thể) ----
  'sonmon': 'the sect mountain gate: TWO COLOSSAL golden-bronze CHINESE JIAN SWORDS (narrow cloud-shaped winged guards, red tassels, cloud patterns engraved on the blades; NOT European cross-hilt swords) stuck point-down into warm brown rocks serve as the gate pillars, between their hilts a double-eave golden-brown tiled gate roof with a blank black gold-rimmed plaque FLOATS in mid-air touching nothing, below it a stairway of separate FLOATING tan stone slabs climbs up through the gate, a thick solid beige cloud wraps each sword',
  'nghisu': 'the great council hall: the grandest palace of the sect, LOW and very WIDE, double-eave golden-brown roofs with dragon ridge ornaments, standing directly on the ground line, at each side one small FLOATING rock islet carrying a little pavilion, tied to the palace by an iron chain',
  'nhiemvu': 'the sect mission hall: a wide hall with red pillars whose whole front wall is a huge dark board covered with rows of hanging mission tokens (gold, cream and red), a few small disciples standing in front, above the roof a GIANT bronze bell FLOATS in mid-air with a fan of golden command tokens flying around it',
  'tangkinh': 'the scripture library: a six-storey pagoda whose two lower storeys stand on the ground while the four upper storeys are SEPARATE and FLOAT one above another, shifted left and right with clear gaps between them, each on a broken rock slab, every storey has carved lattice windows full of scrolls and books; open books with lines of writing strokes and carved golden-bronze tablets with tassels fly in the air at both sides',
  'tubao': 'the treasure pavilion: a three-storey treasury whose upper two storeys are SEPARATE and FLOAT above the lower one on bronze slabs with clear gaps, behind the top storeys a GIANT round solid bronze mirror stands like a halo, an open chest overflowing with gold at each side of the door',
  'danphong': 'the alchemy chamber: a building SHAPED LIKE A GIANT three-legged bronze PILL FURNACE: the round bronze furnace body with two ring handles is the house itself, made entirely of golden-brown cast BRONZE METAL with embossed cloud and beast patterns and rows of studs, not stone, not plaster (round wooden door in the belly, two round glowing yellow windows), golden-brown double-eave roofs are its lid, orange fire burns under the legs, a small solid beige cloud floats above the top, four bronze pills float at the sides',
  'luyenkhi': 'the artifact forge: a small natural VOLCANO of dark brown rock with fire bursting from its crater and a stream of orange lava, only one roofed furnace mouth glowing orange built into its foot; beside it a dark iron anvil with a red-hot bar, above the anvil a GIANT FORGING HAMMER FLOATS in mid-air: a massive solid block of dark bronze metal with engraved gold bands as its head, hanging down, and a long wooden handle above (the hammer head is metal, NOT a building), four new bronze Chinese jian swords with red tassels hang point-down in the air',
  'lieuthuong': 'the healing hall: a round pavilion with red pillars, a round door and a double-eave roof sits in the heart of a GIANT apricot LOTUS FLOWER with many layered petals, every petal with fine ink veins and a dark outline, that FLOATS in the air, a golden medicine gourd hangs on each side of the pavilion, below the lotus a round stone-rimmed spring pool of opaque tan water from which big water drops rise UPWARD to the lotus',
  'tinhthat': 'the cultivation chambers: a rock pillar split into FOUR SEPARATE boulders of warm mid-brown rock (fully colored, layered ink hatching, small twisted pines in the cracks) FLOATING one above another with clear gaps, round stone cave doors sealed with yellow talismans carved in the boulders, on the topmost boulder a black-haired cultivator with a topknot and ochre robe sits cross-legged in meditation in front of a thick solid golden-bronze halo ring with engraved runes; no chains, no roofs',
  'dienvo': 'the martial training ground: NOT a house, a low round two-step stage of warm ochre stone, in its middle a COLOSSAL golden-bronze Chinese jian sword monument stuck point-down, its blade engraved with cloud patterns, at each side four bronze Chinese jian flying swords with red tassels FLOAT point-down in a fan rising outward, wooden training dummies and red spear racks stand on the stage; narrow Chinese winged guards, NOT European cross-hilt swords',
  'linhdien': 'the spirit herb fields: NOT a house, THREE small FLOATING EARTH ISLANDS of rich brown soil and rock arranged like steps in the air, each planted with a row of big spirit herbs: lotus-like blossoms with pointed petals in red, gold and orange, reddish-brown lingzhi mushrooms with golden rings, pointed brown-olive leaves; an opaque tan stream with ink ripple lines falls from island to island, a little thatched hut on the top one',
  'linhthu': 'the spirit-beast peak: a brown rocky crag with three round cave mouths, a young golden qilin with two small horns looking out of the middle cave, on top of the crag a big nest of woven branches, above the nest a GIANT speckled spirit-beast EGG FLOATS in mid-air with small rock shards around it, a red-crowned crane stands on the left slope; friendly, not scary',
  'huyettri': 'a blood pool: NOT a house, a dark-red pool rimmed with dark stone, four tall pointed black stone pillars around it, above the pool a GIANT solid dark-red SPHERE OF BLOOD FLOATS bound by iron chains to the pillars, two streams of blood curl UPWARD from the pool to the sphere, a horned beast skull at the front edge of the pool',
  'luyenhon': 'a soul-refining hall: ONE solid black four-storey pagoda, behind it stands a HUGE thick solid bronze-brown RING like a halo, nine large intact dusk-plum soul banners, each with a gold diamond-shaped talisman emblem (never a round dot), hang side by side along the upper half of the ring, solid dusk-purple flames burn at both sides of the door',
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
          'tidy and elegant, finely carved eaves, brackets and ridge ornaments drawn with crisp lines; NOT old, NOT ruined, NOT weathered, no cracks, no torn cloth. EVERY surface is fully colored with warm mid-tones '
          '(rock mid-brown, stone ochre, metal golden-bronze); never leave any part as pale uncolored line art.')
MAU_CT = MAUSAC
MAU_CT_MA = MAUSAC_MA
# mọi phần huyền ảo phải là KHỐI ĐẶC: nét mảnh / trong suốt trên nền xanh khi tách nền sẽ loang vệt xanh (bản thử 3)
HUYEN = ('MAGIC (drawn as flat ink illustration, not glowing 3D light): its floating parts stay floating. Every magic element (ring, cloud, flame, water, crystal, banner) is a SOLID OPAQUE shape '
         'with a closed dark ink outline and a flat warm fill, exactly the parts shown in the sketch. Do NOT add any other cloud, smoke, glow, halo, mist, light ray or thin line strokes on the green background. ')
# không phải nhà: không ghép câu kiểu nhà của bộ (NHA), nếu không Qwen tự thêm cả toà nhà hoặc đổi chất liệu (bản thử 4: truyền tống trận, lò đan)
KHONG_NHA = {'luyenkhi', 'board', 'laibuon', 'truyen', 'ghost', 'amhoi', 'loidai', 'sonmon', 'danphong', 'tinhthat', 'dienvo', 'linhdien', 'linhthu', 'huyettri'}
TU = {'shop', 'doilt', 'ghost', 'amhoi', 'loidai', 'thuongcac', 'truyen', 'sonmon', 'nghisu', 'nhiemvu', 'tangkinh', 'tubao', 'danphong', 'luyenkhi',
      'lieuthuong', 'tinhthat', 'dienvo', 'linhdien', 'linhthu', 'huyettri', 'luyenhon'}
THEM = ' Every gap inside and around the building shows the same flat green background; NO scenery, NO ground, NO base, NO text.'
MAU_NEN = ['src/assets-goc/dia-diem-roi/mau/canh-mau-0.webp', 'src/assets-goc/dia-diem-roi/mau/canh-mau-1.webp', 'src/assets-goc/dia-diem-roi/mau/canh-mau-2.webp']
MAU_LIEN = 'src/assets-goc/canh-dd/mau-lien-tong.webp'   # ảnh mẫu người dùng gửi 2026-12-08 (không tính góc máy)
MAU = ['src/assets-goc/dia-diem-roi/mau/thanh-0.webp', 'src/assets-goc/dia-diem-roi/mau/tutran-3.webp', 'src/assets-goc/dia-diem-roi/mau/tong-0.webp']

MA_DOI = [('golden-bronze', 'blackened dark bronze'), ('golden-brown cast BRONZE', 'blackened dark BRONZE'), ('golden-brown', 'black'), ('golden-ochre', 'dark brown'), ('warm ochre', 'dark brown'),
          ('warm mid-brown', 'near-black brown'), ('warm brown', 'near-black brown'), ('solid beige cloud', 'solid dusk-plum cloud'), ('apricot LOTUS', 'dark blood-red LOTUS'), ('opaque tan water', 'opaque dark blood-red liquid'), ('big water drops', 'big dark-red blood drops'),
          ('amber', 'blood-red'), ('orange fire', 'plum-purple fire'), ('ochre robe', 'black robe'), ('disciples', 'black-robed disciples'), ('tan stone', 'dark brown stone')]
def ta(bo, k):   # lời tả công trình; bộ ma đạo đổi sang chất liệu tối, âm u
    t = CT[k]
    if bo == 'ma':
        for a, b in MA_DOI: t = t.replace(a, b)
        t += '. Overall DARK, gloomy and menacing: recolor the light parts of the sketch with dark iron, black tiles, near-black rock and dull blood-red accents'
    return t

def phac_tong(bo):
    """Phác nền tông môn: trời trống, nhiều lớp núi cột cao, biển mây cuộn; mỗi SLOT là đỉnh phẳng của một đảo đá lơ lửng (hàng trên có vài ngọn núi cột)."""
    ma = bo == 'ma'; rnd = random.Random('tong' + bo); im = Image.new('RGB', (W, H)); d = ImageDraw.Draw(im)
    sky, duoi = ((112, 78, 62), (84, 62, 56)) if ma else ((204, 174, 134), (192, 160, 118)) if os.environ.get('LIEN') == '1' else ((224, 193, 152), (215, 181, 135))   # kiểu liền: trời tối hơn mặt bệ, không thì máy vẽ không thấy bệ
    for y in range(H): d.line([(0, y), (W, y)], fill=tuple(int(p + (q - p) * y / H) for p, q in zip(sky, duoi)))
    for k, col in enumerate([(98, 70, 60), (84, 60, 54), (70, 50, 48)] if ma else [(205, 170, 124), (188, 152, 108), (168, 134, 94)]):   # núi cột cao thon, xa -> gần
        x = rnd.randint(-40, 40)
        while x < W + 60:
            w = rnd.randint(60, 130); top = H * (.19 + .09 * k) + rnd.random() * H * .16
            d.polygon([(x - w, H), (x - w * .55, top + 90), (x - w * .2, top + 12), (x, top), (x + w * .25, top + 22), (x + w * .5, top + 100), (x + w, H)], fill=col); x += rnd.randint(110, 230)
    may, may2 = ((122, 96, 92), (104, 80, 80)) if ma else ((226, 200, 160), (212, 180, 136))
    def cum(x, y, w, c):   # cụm mây: nhiều vòm tròn trên một đáy phẳng
        for i in range(5): r = w * (.10 + .07 * math.sin(math.pi * (i + .5) / 5)); cx = x - w * .4 + i * w * .2; d.ellipse((cx - r, y - r, cx + r, y + r * .6), fill=c)
    for j in range(4):   # biển mây: bốn hàng
        y = H * ((.90 + .025 * j) if DOC else (.70 + .085 * j))   # bản dọc: biển mây thấp, không nuốt hai hàng bệ dưới
        for i in range(-1, 8): cum(i * 230 + (j % 2) * 115, y, 300, may if j % 2 else may2)
        d.rectangle((0, y + 10, W, H), fill=may if j % 2 else may2)
    da, da2, mat = ((52, 38, 40), (74, 54, 52), (136, 104, 88)) if ma else ((132, 102, 68), (160, 126, 86), (244, 226, 188) if os.environ.get('LIEN') == '1' else (224, 193, 146))
    COT = {2}   # chỗ là núi cột (đứng từ biển mây), còn lại là đảo bay
    for n, (sx, sy, sw) in sorted(enumerate(SLOT['tong']), key=lambda q: q[1][1]):
        x0, x1, y, w = (sx - sw * .62) * W, (sx + sw * .62) * W, sy * H, sw * W * 1.24   # bệ rộng hơn chỗ đặt ~24% (người dùng 2026-12-08: nền cũ không đủ chỗ)
        if n in COT:
            day = H * (.95 if DOC else .74); pts = [(x0, y), (x1, y), (x1 - w * .10, y + 50), (x1 - w * .18, y + 120), (x1 - w * .12, day), (x0 + w * .12, day), (x0 + w * .2, y + 130), (x0 + w * .08, y + 60)]
        else:
            s = min(w * .52, 105); pts = [(x0, y), (x1, y), (x1 - w * .04, y + s * .22)]
            for i in range(7): f = (i + .5) / 7; pts.append((x1 - w * .06 - f * w * .88, y + s * (.25 + .75 * math.sin(math.pi * f)) * (.72 if i % 2 else 1)))
            pts.append((x0 + w * .04, y + s * .22))
        d.polygon(pts, fill=da); d.polygon([(x0 + w * .12, y + 4), (x0 + w * .45, y + 4), (x0 + w * .4, y + w * .2), (x0 + w * .2, y + w * .14)], fill=da2)
        dd_ = max(10, w * .07); d.ellipse((x0 - 6, y - dd_ * 1.6, x1 + 6, y + dd_ * .5), fill=mat)   # mặt bằng nhìn hơi từ trên: dày, rõ là sân rộng
    for n in (() if DOC else COT): sx, sy, sw = SLOT['tong'][n]; cum(sx * W, H * .73, sw * W * 1.15, may)
    for x, y, w in (() if DOC else ((.39, .50, 150), (.50, .74, 190), (.02, .47, 150), (.75, .76, 170), (.99, .72, 150))): cum(x * W, y * H, w, may)   # bản dọc: không mây đè lên bệ
    d.rectangle((0, 0, W, int(H * TREN)), fill=sky)
    return im.filter(ImageFilter.GaussianBlur(1.2))

def phac_lien(bo, bc):
    """Kiểu liền cho thành trấn (người dùng 2026-12-08): đất bằng của phàm nhân, mỗi SLOT là một nền đất tự nhiên (sân đất nện, viền kè đá thấp),
    nối bằng đường đất; chỉ đồi thấp ở xa, không biển mây, không núi trùng điệp, không bệ thanh gỗ."""
    rnd = random.Random(bo + bc + 'lien'); im = Image.new('RGB', (W, H), (215, 181, 135)); d = ImageDraw.Draw(im)
    for y in range(H): d.line([(0, y), (W, y)], fill=tuple(int(s + (g - s) * y / H) for s, g in zip((232, 210, 172), (214, 186, 140))))
    for k, (y0, amp, col) in enumerate([(0.26, 0.05, (214, 192, 156)), (0.31, 0.035, (200, 174, 132))]):   # hai lớp đồi thấp ở xa
        pts = [(0, H)]; x = 0
        while x <= W: pts.append((x, H * (y0 - amp * (0.5 + 0.5 * math.sin(x / W * 6.3 * (1.3 + k) + rnd.random()))))); x += 40
        pts += [(W, H)]; d.polygon(pts, fill=col)
    d.rectangle((0, int(H * 0.33), W, H), fill=(196, 166, 120))   # mặt đất
    ys = sorted(t[1] for t in SLOT[bc]); rows = [[ys[0]]]
    for y in ys[1:]:
        (rows[-1].append(y) if y - rows[-1][-1] < 0.07 else rows.append([y]))
    def song(y, a):   # đường mép lượn nhẹ
        ph = rnd.random() * 6; return [(x, y + a * math.sin(x / W * 9 + ph) + rnd.uniform(-2, 2)) for x in range(-20, W + 41, 40)]
    for r in rows:   # tầng ruộng bậc thang trên sườn đồi thoải: sau -> trước; mặt tầng sáng, kè đá phía trước
        y0, y1 = min(r) * H, max(r) * H; top = song(y0 - H * 0.06, 6); front = song(y1 + H * 0.012, 5)
        wall = [(x, y + H * 0.045) for x, y in front]
        d.polygon(front + wall[::-1], fill=(132, 108, 78))
        d.polygon(top + front[::-1], fill=(226, 198, 154))
        for _ in range(int(W / 140)):   # bậc đá xuống tầng dưới, ở chỗ không có bệ
            x = rnd.uniform(0.05, 0.95)
            if any(abs(x - sx) < sw * 0.7 for sx, sy, sw in SLOT[bc] if abs(sy * H - y1) < H * 0.06): continue
            yy = y1 * 1 + H * 0.012; d.rectangle((x * W - 10, yy, x * W + 10, yy + H * 0.05), fill=(208, 180, 136))
        for _ in range(14):   # cây giữa các bệ trên tầng, sát mép sau
            x = rnd.uniform(0, W)
            if any(abs(x / W - sx) < sw * 0.62 for sx, sy, sw in SLOT[bc] if abs(sy - r[0]) < 0.09): continue
            y = y0 - H * 0.03; rr = rnd.uniform(14, 26); d.ellipse((x - rr, y - rr * 1.5, x + rr, y + rr * 0.4), fill=(112, 90, 62))
    for (x0, x1) in [(0, W * 0.09), (W * 0.91, W)]:   # tiền cảnh hai góc dưới: cây đá tối như cảnh tông môn
        for _ in range(8):
            x = rnd.uniform(x0, x1); y = H * rnd.uniform(0.66, 1.0); rr = rnd.uniform(30, 60); d.ellipse((x - rr, y - rr * 1.5, x + rr, y + rr), fill=(92, 72, 50))
    d.rectangle((0, 0, W, int(H * TREN)), fill=(232, 210, 172))
    return im.filter(ImageFilter.GaussianBlur(2.0))

def phac(bo, bc):
    """Bản phác: trời nhạt, núi xa, các bệ đất bằng sáng ở đúng SLOT (để Qwen vẽ lại giữ nguyên chỗ)."""
    if bc == 'tong': return phac_tong(bo)
    if os.environ.get('LIEN') == '1' and bo != 'ma': return phac_lien(bo, bc)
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
    d.rectangle((0, 0, W, int(H * TREN)), fill=sky)   # dải trên cùng: trời trống (chừa danh sách NPC)
    return im.filter(ImageFilter.GaussianBlur(1.2))

def nan_mod():   # nan_mau của tools/dia-diem-roi.py (chặn xanh lá, chặn độ sáng tới màu giấy)
    import types; src = open('tools/dia-diem-roi.py', encoding='utf-8').read(); a = src.index('SANG_MAX'); b = src.index('\n', a); c = src.index('def nan_mau'); e = src.index('\nif A[0]', c)
    m = types.ModuleType('nm'); exec('import numpy as np\nfrom PIL import Image\n' + src[a:b] + '\n' + src[c:e], m.__dict__); return m
def be_hoa(im):   # trắng, xám trắng, xám nhạt (ít sắc) -> vàng be theo độ sáng (người dùng 2026-11-30: tông vàng be, tránh trắng / xám trắng)
    a = np.asarray(im.convert('RGBA')).astype(np.float32); rgb = a[..., :3]; mx = rgb.max(2); mn = rgb.min(2); sat = (mx - mn) / np.maximum(mx, 1)
    L = rgb.mean(2); w = (np.clip((0.22 - sat) / 0.22, 0, 1) * np.clip((L - 90) / 60, 0, 1))[..., None]
    be = np.array([215, 181, 135], np.float32) * (L / 190.0)[..., None]
    a[..., :3] = rgb * (1 - w * 0.85) + np.clip(be, 0, 224) * (w * 0.85)
    return Image.fromarray(a.clip(0, 255).astype(np.uint8))
def vang_nhe(im, k=float(os.environ.get('VANG', 0.45))):   # nền kiểu liền: ngả vàng be nhẹ (người dùng 2026-12-08: vàng như bản đồ nhưng nhạt hơn, chỉ tăng chút xíu)
    return Image.blend(im.convert('RGB'), be_hoa(im).convert('RGB'), k)
def khu_la(im):   # công trình: chỉ khử xanh lá (kênh xanh <= đỏ, lam), giữ độ sáng và độ rực
    a = np.asarray(im.convert('RGBA')).astype(np.float32); a[..., 1] = np.minimum(a[..., 1], np.maximum(a[..., 0], a[..., 2]) * 0.98)
    return Image.fromarray(a.clip(0, 255).astype(np.uint8))
A = sys.argv[1:]
if A[0] == 'nen':
    bo, bc = A[1], A[2]; m = nap('m', 'tools/quan-ve.py'); lo = nap('lo', 'tools/quan-ve-lo.py'); dd = nan_mod()
    p = OD + f'nen-{bo}-{bc}' + ('-doc' if DOC else '') + '-phac.png'; phac(bo, bc).save(p); lo.up(p)
    for f in MAU_NEN: lo.up(f)
    P = ('Image 1 is a rough layout sketch. Repaint it into ONE finished background painting for a Chinese fantasy (xianxia) game location screen, '
         'wide landscape, in EXACTLY the hand-drawn style and colors of images 2 to 4 (crops of the same game world map: brown-black ink outlines, ink hatching on mountains and trees, sepia wash on aged cream paper): ' + CANH[bo] + '. ' + (MAUSAC_MA if bo == 'ma' else MAUSAC) + ' '
         'VIEW: strict FRONT VIEW like a 2D side-view game backdrop or a theatre stage, horizon high, layers of mountains one behind another, NO bird-eye perspective. '
         + ('HIGH ABOVE THE CLOUDS: every light flat top in the sketch is the flat SUMMIT of a small FLOATING ROCK ISLAND (with hanging roots and broken rock underneath) or of a tall slender PILLAR MOUNTAIN rising from a sea of clouds, '
            'keep each one at the same place and width, its summit flat and EMPTY (buildings are added later); a sea of clouds fills the bottom, curling ink LINE-ART scroll clouds (outlined curls with cream fill, not soft mist) drift between the islands, '
            'many tall slender peaks in layers in the far distance, a few thin waterfalls falling from islands into the clouds, hanging roots, small twisted pines on the rock SIDES only. The summits stay bare. Warm beige clouds, never white or grey. NO terraces, NO stone retaining walls. '
            if bc == 'tong' else '')
         + ('' if bc == 'tong' else 'KEEP the layout exactly: every light horizontal ledge in the sketch stays a level terrace at the same height and width: a flat earthen terrace top with sparse grass, held by a low rough dry-stone retaining wall below it, slightly irregular natural outline (every terrace in the sketch must be kept, the upper ones too); it stays EMPTY; between and below the terraces: grassy slopes, rocks, trees and winding paths painted with detail, never a flat dark mass '
         '(buildings will be placed on them later); connect ledges with small paths and stairways. ')
         + 'The top band of the picture is open sky and mist only, nothing tall there. '
         'NO buildings, NO houses, NO people, NO text, NO frame. Soft depth: far mountains pale, near rocks darker.')
    LIEN = os.environ.get('LIEN') == '1'   # kiểu mới 2026-12-08 (người dùng gửi ảnh mẫu mau-lien-tong.webp): phong cảnh liền mạch, có sương, tông môn có điểm sáng
    if LIEN:
        MAU_NEN = MAU_NEN[:1] + [MAU_LIEN]   # ảnh mẫu người dùng để sau (ảnh 3, chỉ lấy màu): để đầu thì chép cả rồng, vòng phù văn
        P = ('Image 1 is a rough layout sketch. Repaint it into ONE finished, richly detailed background painting for a Chinese fantasy (xianxia) game location screen, '
             'Image 2 shows the ink line style of the game. Image 3 is ONLY a palette reference (Chinese ink-wash painting: fine brown-black ink lines, pale mist, cream paper tone, muted sepia and grey-green washes). '
             'Do NOT copy image 3: not its composition, not its mountain shapes, not its waterfalls, bridges, creatures or any object in it; the picture must look like a DIFFERENT place. '
             'The layout comes ONLY from the sketch (image 1) and the setting below. NO dragon, NO creatures, NO animals except tiny far birds, NO glowing circles or rune rings on the ground. '
             'VIEW is a FRONT VIEW like a 2D game backdrop, horizon high' + (', TALL PORTRAIT picture for a phone screen: the place rises in levels from bottom to top' if DOC else '') + '. Setting: ' + CANH[bo] + '. '
             + (('ONE CONNECTED PLACE, not separate pedestals: every light flat ledge in the sketch stays a WIDE, level, EMPTY plateau at the same place and AT LEAST the same width, its flat top clearly visible from slightly above (big buildings are added later on top), '
             'and the ledges are LINKED to each other by the landscape itself: cliffs and rock shelves, stone stairways, winding paths, small arched stone bridges over ravines, waterfalls pouring between levels, streams, pines and old twisted trees on the cliff sides. '
             'Depth: many layers of tall peaks fading into soft mist in the distance, mist and clouds drifting between the levels, darker detailed rocks and trees in the foreground corners. ')
             if bc == 'tong' else
             ('A MORTAL ' + ('walled city' if bc == 'thanh' else 'small town') + ' site, ONE CONNECTED PLACE seen from the front and slightly above, built on a GENTLE HILLSIDE of broad earthen TERRACES like a Chinese hill village: '
             'each light band in the sketch is one wide, level terrace of packed earth and worn flagstones (EMPTY: buildings are added later on top), held up in front by a rough stone retaining wall; '
             'the terraces are linked by stone stairways and ramps, dirt lanes, a small stream with a stone bridge, wells, low walls and fences, vegetable plots, haystacks, willows, elms and bamboo groves; '
             'farmland and a few low hills only in the far distance. Richly detailed everyday ground. '
             'Same ink-wash PAINTING STYLE and richness as a xianxia sect scene: fine brown-black ink outlines on everything, layered depth, darker detailed trees and rocks in the bottom corners. '
             'NO circles, NO rings, NO fenced round yards, NO pens. Sepia, ochre and warm beige ground, muted olive trees, no bright green grass. '
             'NO sea of clouds, NO floating rocks, NO tall cliffs, NO pillar mountains, NO layers of steep peaks, NO waterfalls; only a thin light haze far away. '))
             + 'NO people, NO human figures anywhere (user request 2026-12-08); only a few birds far away. '
             + ('MAGIC ACCENTS (only two, small): ' + ', '.join(random.Random(bo + bc).sample(['faint glowing jade-green veins in one cliff', 'a ribbon of luminous mist winding around one peak',
                'a few floating rocks with tiny trees', 
                'an ancient stone stele with a faint golden glow', 'a waterfall that flows upward into the clouds'], 2)) + '. '
                'The sect floats high above the world: some ledges are summits of tall pillar mountains or floating rock masses rising from a sea of clouds, joined by bridges and stairs. '
                if bc == 'tong' else 'No magic glow here, it is a mortal place: farmland, trees, river, rocks. ')
             + ('Overall darker and gloomy: black rock, dead trees, purple-grey fog, blood-red glow instead of jade. ' if bo == 'ma' else '')
             + 'The top band of the picture is open sky and pale mist only, nothing tall there. NO buildings, NO houses, NO walls, NO text, NO frame, NO seal stamps.')
    mk = OD + 'mask-nen.png'; Image.new('L', (W, H), int(255 * float(os.environ.get('MANH', 0.86)))).save(mk); lo.up(mk)   # vẽ lại ~86%: giữ chắc vị trí các gờ trong phác
    if LIEN: lo.up(MAU_LIEN)
    rs = int(os.environ.get('RES', W)); nm = int(os.environ.get('SO_MAU', 3))   # tông môn từng làm ComfyUI tắt ở khổ 1536: thử khổ nhỏ hơn, ít mẫu hơn
    w = m.wf(os.path.basename(p), P, 7 + len(bo + bc) + int(os.environ.get('SEED', 0)), f'canh-{bo}-{bc}', img2=os.path.basename(MAU_NEN[0]), res=rs)
    for i, f in enumerate(MAU_NEN[1:nm]):
        kk = str(40 + i); w[kk] = {'class_type': 'LoadImage', 'inputs': {'image': os.path.basename(f)}, '_meta': {'title': f'Mẫu {i + 3}'}}
        w['8']['inputs'][f'images.image_{i + 3}'] = [kk, 0]
    ra = OD + f'nen-{bo}-{bc}' + ('-doc' if DOC else '') + '.png'; lo.chay(w, ra)
    if LIEN: open(ra[:-4] + '.lien', 'w').close()   # kiểu liền: giữ sương nhạt và ánh ngọc, không ép màu (xuat cũng bỏ be_hoa)
    else: dd.nan_mau(Image.open(ra).convert('RGB')).save(ra)
    print('nền', bo, bc, 'xong', flush=True)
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
                 'replace the flat shapes with finely drawn architecture, rock and ornaments. Add chains ONLY where the sketch shows them. Walls are smooth, clean and freshly finished. The other images are style samples of the game map (only for the ink line style). '
                 'Refine every crude sketch shape into an elegant, richly ornamented object. '
                 'What it is: ' + ta(bo, k) + (('. Draw exactly these parts and materials only: do NOT add any extra building, palace, hall, wall or roof that is not in the sketch. ' + VUNG.get(bo, '')) if k in KHONG_NHA
                                           else ', in ' + NHA[bo] + '. No blank walls: fill them with carved windows, beams and ornaments. '))
        else:
            P = ('Image 1 is a blank flat green canvas. The other images are style samples of the game map (only for the ink line style). '
                 'On the green canvas paint ONE single isolated building for a game location screen: ' + ta(bo, k) + ', in ' + NHA[bo] + '. '
                 'The building is drawn large, about 70% of the canvas width, fully inside the canvas with a clear green margin on every side. ')
        P += CAM + ' ' + NET_CT + ' ' + (HUYEN if k in TU else '') + (MAU_CT_MA if bo == 'ma' else MAU_CT) + THEM
        w = m.wf(os.path.basename(ph) if co_phac else 'xanh.png', P, 300 + sum(map(ord, bo + k)) + int(os.environ.get('SEED', 0)), f'ct-{bo}-{k}', img2=os.path.basename(MAU[0]), res=1024)
        for i, f in enumerate(MAU[1:]):
            kk = str(40 + i); w[kk] = {'class_type': 'LoadImage', 'inputs': {'image': os.path.basename(f)}, '_meta': {'title': f'Mẫu {i + 3}'}}
            w['8']['inputs'][f'images.image_{i + 3}'] = [kk, 0]
        xr = OD + f'ct-{bo}-{k}-xanh.png'; lo.chay(w, xr)
        be_hoa(nan_mod().nan_mau(hr.cat_sat(hr.tach_xanh(Image.open(xr), 0.0002)))).save(ra); print('công trình', bo, k, 'xong', flush=True)
elif A[0] == 'tach':   # python tools/canh-dd.py tach [bộ-khoá…]: tách nền lại từ ct-*-xanh.png đã vẽ (không vẽ lại)
    import glob
    hr = nap('hr', 'tools/hinh-roi.py')
    for xr in glob.glob(OD + 'ct-*-xanh.png'):
        n = os.path.basename(xr)[3:-9]
        if A[1:] and n not in A[1:]: continue
        be_hoa(nan_mod().nan_mau(hr.cat_sat(hr.tach_xanh(Image.open(xr), 0.0002)))).save(OD + f'ct-{n}.png'); print('tách', n)
elif A[0] == 'xuat':   # -> src/assets/ui/cn-nen-<bộ>-<bố cục>.webp, cn-<bộ>-<khoá>.webp
    import glob
    for f in glob.glob(OD + 'nen-*.png'):
        if f.endswith('-phac.png'): continue
        b = os.path.basename(f)[4:-4]; im = Image.open(f).convert('RGB'); im = im if b.startswith('ma-') else vang_nhe(im) if os.path.exists(f[:-4] + '.lien') else be_hoa(im).convert('RGB')   # trời, mây xám -> vàng be
        im.resize((864, 1296) if b.endswith('-doc') else (1536, 864), Image.LANCZOS).save(f'src/assets/ui/cn-nen-{b}.webp', 'WEBP', quality=80)
    n = 0
    for f in glob.glob(OD + 'ct-*.png'):
        if f.endswith('-xanh.png'): continue
        b = os.path.basename(f)[3:-4]; im = Image.open(f).convert('RGBA'); bb = im.getchannel('A').point(lambda v: 255 if v > 24 else 0).getbbox()
        if not bb: continue
        im = im.crop(bb)
        if im.width > 420: im = im.resize((420, round(im.height * 420 / im.width)), Image.LANCZOS)
        im.save(f'src/assets/ui/cn-{b}.webp', 'WEBP', quality=82); n += 1
    print('xuất', n, 'công trình')
