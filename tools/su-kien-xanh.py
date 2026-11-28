# Vẽ MỚI 8 hình sự kiện trên nền xanh rồi tách nền -> khử xanh (2026-11-29): python tools/su-kien-xanh.py [nhóm ...]
# Vẽ MỚI hình sự kiện trên nền xanh (hinh-roi ve) rồi tách nền -> khử xanh -> src/assets/ui/map-ev-<k>.webp
import subprocess, sys, os
from PIL import Image
NHOM = {
  'nguoi': "an old white-bearded man in a ragged robe sitting exhausted, leaning on a wooden staff, a small cloth bundle beside him",
  'thu': "a sealed paper letter tied with a red cord next to a small wooden message tube",
  'yeu': "a menacing demon wolf with bristling fur and glowing eyes, snarling, crouched ready to pounce",
  'ruong': "a small old wooden treasure chest with bronze fittings, lid slightly open with a faint golden glow",
  'cuop': "two masked bandits with sabres, one raising his blade",
  'mo': "a weathered stone grave tablet with a broken sword stuck in the earth beside it and a small dead twisted tree",
  'di': "a strange shimmering spiritual light rising in a spiral of mist from a cracked stone",
  'buon': "a travelling merchant in a straw hat carrying a shoulder pole with two baskets of goods",
}
THEM = ". Every gap inside and around the subject shows the same flat green background; there is NO white paper and NO white area anywhere"
for k in (sys.argv[1:] or NHOM):
    subprocess.run([sys.executable, 'tools/hinh-roi.py', 've', 'ev2-' + k, NHOM[k] + THEM], check=True)
    im = Image.open(f'work/hinh-roi/ev2-{k}.png'); im.thumbnail((256, 256), Image.LANCZOS); im.save(f'src/assets/ui/map-ev-{k}.webp', 'WEBP', quality=90); print(k, im.size, flush=True)
print('HET', flush=True)
