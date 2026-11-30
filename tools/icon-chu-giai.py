# Bộ icon chú giải / dấu tròn địa điểm, vẽ riêng cho Phù Sinh (2026-11-29): nét mực nâu đen như bản đồ, nền xanh lá rồi tách (tools/hinh-roi.py)
#   python tools/icon-chu-giai.py [khoá ...]     -> src/assets/ui/map-ic-<khoá>.webp (128px, nền trong)
#   SEED= đổi hạt giống. Khoá = loại nơi (TYPE_NAME) hoặc 'e-<loại thực thể>'.
import sys, os, importlib.util
from PIL import Image
A = sys.argv[1:]; sys.argv = ['x']
def nap(t, p):
    s = importlib.util.spec_from_file_location(t, p); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
m = nap('m', 'tools/quan-ve.py'); lo = nap('lo', 'tools/quan-ve-lo.py'); hr = nap('hr', 'tools/hinh-roi.py')
IC = {
  'tran': "two small tiled-roof village houses side by side", 'thanh': "a city gate tower on a crenellated stone wall",
  'tutran': "a small two-storey pavilion with a tall spirit banner beside it", 'tuthanh': "a tall multi-roofed pagoda gate tower with a cloud curl beside it",
  'cho': "a market stall with a cloth awning and two hanging round lanterns", 'tong': "a stone memorial archway (paifang) at the top of steps in front of a sharp mountain peak",
  'ancu': "a small thatched hermit hut under a leaning pine", 'ai': "a fortified gate between two steep cliffs",
  'rung': "a cluster of three pine trees", 'nui': "two steep jagged mountain peaks", 'song': "three flowing wavy lines of a river",
  'bien': "a big curling sea wave with foam crest", 'hoang': "a dead leafless tree with a few rocks", 'dam': "tall marsh reeds rising from still water",
  'thien': "a small floating rock island with a pavilion and a cloud under it", 'linhdia': "a lotus flower on a small spirit spring with a glow",
  'duoc': "a medicinal herb plant with a gourd bottle beside it", 'khoang': "a pickaxe leaning on a pile of ore crystals",
  'dong': "a dark cave mouth in a rock", 'dongthien': "a cave mouth with a glowing light and a tiny pavilion roof inside",
  'phe': "a ruined house with a collapsed roof", 'ma': "a horned demon skull wreathed in dark flame", 'sao': "a cave mouth with bones scattered before it",
  'bicanh': "a round moon gate doorway with a swirling vortex inside", 'como': "a grave mound with an upright stone tablet",
  'yeusao': "a twisted thorny nest with two glowing eyes inside", 'ditich': "two broken ancient stone pillars",
  'e-thuong': "a covered merchant cart pulled by an ox", 'e-thutrieu': "a roaring tiger head", 'e-tuantra': "a young disciple holding a sword, walking",
  'e-thienkieu': "a proud young cultivator in flowing robes with a sword on his back", 'e-truysat': "a hooded assassin holding a dagger",
  'e-di': "a radiant star with spiral auspicious clouds", 'e-khach': "a traveller in a straw hat walking with a staff",
}
P = lambda t: ("Image 1 is a sample of an antique hand-painted Chinese fantasy world map. Draw ONE small simple ICON in the same ink style: "
               "bold thick brown-black ink brush strokes, a little dark ink wash, very few details so it stays readable at a tiny size, strong clear silhouette. Subject: " + t +
               ". Centered, complete, nothing cut off, " + hr.XANH)
REF = ('work/quan-5/ref-phong.png' if __import__('os').path.exists('work/quan-5/ref-phong.png') else 'src/assets-goc/dia-diem-roi/mau/ref-phong.webp'); lo.up(REF); os.makedirs('work/icon', exist_ok=True)
for k in (A or [k for k in IC if k.startswith('e-')]):   # icon địa điểm đã chuyển sang SVG (ui/40-dau-noi.js)
    seed = int(os.environ.get('SEED', 53)) + len(k); ra = f'work/icon/{k}-xanh.png'
    lo.chay(m.wf(os.path.basename(REF), P(IC[k]), seed, 'ic-' + k, res=512), ra)
    im = hr.cat_sat(hr.tach_xanh(Image.open(ra), giu_nho=0.0008)); w, h = im.size; s = max(w, h)
    sq = Image.new('RGBA', (s, s)); sq.paste(im, ((s - w) // 2, (s - h) // 2)); sq = sq.resize((128, 128), Image.LANCZOS)
    sq.save(f'src/assets/ui/map-ic-{k}.webp', 'WEBP', quality=92); print(k, 'xong', flush=True)
print('HET', flush=True)
