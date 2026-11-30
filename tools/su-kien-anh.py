# Ảnh nhỏ cho điểm sự kiện trên bản đồ (core2/92): mỗi nhóm sự kiện một hình nét mực như bản đồ, nền trong suốt -> src/assets/ui/map-ev-<nhóm>.webp
#   python tools/su-kien-anh.py [nhóm ...]   (SEED= đổi hạt giống)
import sys, os, json, importlib.util
from PIL import Image
sys.argv, A = ['x'], sys.argv[1:]
s = importlib.util.spec_from_file_location('m', 'tools/quan-ve.py'); m = importlib.util.module_from_spec(s); s.loader.exec_module(m)
s = importlib.util.spec_from_file_location('lo', 'tools/quan-ve-lo.py'); lo = importlib.util.module_from_spec(s); s.loader.exec_module(lo)
NHOM = {
  'nguoi': "an old white-bearded man in a ragged robe sitting exhausted by the roadside, leaning on a wooden staff, a small bundle beside him",
  'thu': "a sealed paper letter scroll tied with a red cord, with a small wooden message tube, lying on a flat stone",
  'yeu': "a menacing demon wolf with bristling fur and glowing eyes, snarling, crouched ready to pounce",
  'ruong': "a small old wooden treasure chest with bronze fittings, lid slightly open with a faint glow, half buried among rocks",
  'cuop': "two masked bandits with sabres blocking a road, one raising his blade",
  'mo': "a lonely grave mound with a weathered stone tablet, a broken sword stuck in the earth and a dead twisted tree",
  'di': "a strange shimmering spiritual light rising in a spiral of mist from a cracked stone on the ground",
  'buon': "a travelling merchant with a heavily loaded shoulder pole and two baskets of goods, wearing a straw hat",
}
NHOM.update({
  'dd-thanh': "a large walled ancient Chinese city: crenellated stone walls with a big gate tower, corner towers, a three-storey palace hall and a tall pagoda inside, many tiled roofs, a few pines",
  'dd-tran': "a small market town: a cluster of tiled-roof houses around a street, a two-storey hall, a memorial gateway at the entrance, a few trees",
  'dd-tong': "a grand immortal cultivation sect on a steep mountain: tiers of palace halls and pagodas up the peak, a long stone stairway from a memorial gateway at the foot, a waterfall, bands of white cloud, a small floating rock island with a pavilion",
  'dd-dong': "the dark mouth of a mountain cave among jagged rocks with twisted pines growing over it, a faint mist drifting out",
})
REF = ('work/quan-5/ref-phong.png' if __import__('os').path.exists('work/quan-5/ref-phong.png') else 'src/assets-goc/dia-diem-roi/mau/ref-phong.webp')
P = lambda t: ("Image 1 is a sample of an antique hand-painted Chinese fantasy world map. Paint ONE single small isolated illustration in exactly the same style: "
               "bold confident brown-black ink outlines, dark ink wash shading, warm sepia tones, like the figures on that map. Subject: " + t +
               ". Seen from the front and slightly above. Centered, complete, nothing cut off, on a plain clean pure white background with nothing else at all: no ground plane, no scenery, no frame, no text.")
os.makedirs('work/su-kien', exist_ok=True); lo.up(REF)
for k in (A or NHOM):
    seed = int(os.environ.get('SEED', 31)) + len(k)
    w = m.wf(os.path.basename(REF), P(NHOM[k]), seed, 'ev-' + k, res=768); ra = f'work/su-kien/{k}.png'
    lo.chay(w, ra); im = m.tach(Image.open(ra)); bb = im.getchannel('A').point(lambda v: 255 if v > 24 else 0).getbbox()
    if bb: im = im.crop(bb)
    im.thumbnail((256, 256) if not k.startswith('dd-') else (512, 512), Image.LANCZOS); im.save(f'src/assets/ui/map-ev-{k}.webp' if not k.startswith('dd-') else f'work/su-kien/{k}-rgba.png', **({'format': 'WEBP', 'quality': 90} if not k.startswith('dd-') else {})); print(k, im.size, flush=True)
