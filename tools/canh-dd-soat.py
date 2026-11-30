# Bảng soát công trình trên nền vàng be: python tools/canh-dd-soat.py <bộ> [khoá…]  -> work/canh-dd/soat-<bộ>-<trang>.png (6 hình / trang, ô 520)
import sys, glob, os
from PIL import Image, ImageDraw
bo, ks = sys.argv[1], sys.argv[2:]
L = sorted(f for f in glob.glob(f'work/canh-dd/ct-{bo}-*.png') if not f.endswith('-xanh.png') and (not ks or os.path.basename(f)[4 + len(bo):-4] in ks))
for p in range(0, len(L), 6):
    o = Image.new('RGB', (1560, 1080), (215, 181, 135)); d = ImageDraw.Draw(o)
    for i, f in enumerate(L[p:p + 6]):
        a = Image.open(f).convert('RGBA'); a.thumbnail((505, 505), Image.LANCZOS); x, y = (i % 3) * 520, (i // 3) * 540
        o.paste(a, (x + 8, y + 24), a); d.text((x + 8, y + 6), os.path.basename(f)[3:-4], fill=(60, 20, 10))
    r = f'work/canh-dd/soat-{bo}-{p // 6 + 1}.png'; o.save(r); print(r)
