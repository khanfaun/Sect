# Xuất hình rời địa điểm (work/dia-diem-roi/het/<id>.png, tools/dia-diem-roi.py het) vào game: src/assets/ui/map-dd-<loại>-<số>.webp
# Tông môn: map-dd-tong-<phái>-<số> (phái theo RIENG của dia-diem-roi.py: chính, ma, đan, trận, luyện khí, luyện hồn, độc, kiếm, Phật, ngự thú, phù, khôi lỗi).
# Thành tu sĩ gộp vào thành; trấn tu sĩ giữ riêng (map-dd-tutran-*, dùng cho trấn có quầy đồ tu sĩ). Cắt sát phần trong suốt, thu nhỏ, nén webp.
#   python tools/dd-xuat.py
import json, os, glob
from PIL import Image
pf = 'work/bo-tri/plan.json' if os.path.exists('work/bo-tri/plan.json') else 'src/assets-goc/dia-diem-roi/du-lieu/bo-tri-plan.json'
N = [x for x in json.load(open(pf))['noi'] if x['t'] not in ('song', 'bien')]
PH = ['chinh', 'ma', 'dan', 'tran', 'khi', 'hon', 'doc', 'kiem', 'phat', 'thu', 'phu', 'khoi']
GOP = {'tuthanh': 'thanh'}
CO = {'tong': 640, 'thanh': 480, 'tuthanh': 480, 'ma': 400, 'tutran': 360}
OD = 'src/assets/ui/'
for f in glob.glob(OD + 'map-dd-*.webp'): os.remove(f)
tongs = [x for x in N if x['t'] == 'tong']; dem = {}; n = 0
for x in N:
    p = f"work/dia-diem-roi/het/{x['id']}.png"
    if not os.path.exists(p): continue
    im = Image.open(p).convert('RGBA'); bb = im.getchannel('A').point(lambda v: 255 if v > 24 else 0).getbbox()
    if not bb: continue
    im = im.crop(bb); m = CO.get(x['t'], 300)
    if im.width > m: im = im.resize((m, max(1, round(im.height * m / im.width))), Image.LANCZOS)
    k = 'tong-' + PH[tongs.index(x) % len(PH)] if x['t'] == 'tong' else GOP.get(x['t'], x['t'])
    i = dem[k] = dem.get(k, 0) + 1
    im.save(f'{OD}map-dd-{k}-{i}.webp', 'WEBP', quality=82, method=6); n += 1
print(n, 'hình', dem)
