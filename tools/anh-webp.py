# Đưa mọi ảnh png / jpg đang lưu trong git về .webp (người dùng yêu cầu 2026-11-30: mọi ảnh là webp).
#   python tools/anh-webp.py         -> chỉ liệt kê
#   python tools/anh-webp.py doi     -> đổi rồi xoá bản cũ (bản cũ vẫn còn trong lịch sử git)
# Ảnh là đầu vào của công cụ vẽ: webp KHÔNG mất nét, so lại từng điểm ảnh rồi mới xoá.
# Ảnh chỉ để xem (XEM) và mọi ảnh jpg: nén nhẹ, chất lượng 90.
# Chỉ đụng ảnh đã commit và chưa sửa; ảnh không lưu git (work/, luc-giac/, dia-diem/...) giữ nguyên vì xoá là mất hẳn.
import io, os, re, subprocess, sys
import numpy as np
from PIL import Image

XEM = ('docs/', 'src/assets-goc/dia-diem-roi/tong/', 'src/assets-goc/ban-do/dd/thu-moi/DAT-')
DOI = sys.argv[1:] == ['doi']

def git(*a): return subprocess.run(['git', '-c', 'core.quotepath=off', *a], capture_output=True, text=True, encoding='utf-8', check=True).stdout.splitlines()

sua = {x[3:] for x in git('status', '--porcelain', '--untracked-files=no')}
truoc = sau = n = 0
for f in git('ls-files'):
    if not re.search(r'\.(png|jpe?g)$', f, re.I) or not os.path.exists(f): continue
    ra = os.path.splitext(f)[0] + '.webp'
    if f in sua: print('!! đang sửa dở, bỏ qua:', f); continue
    if os.path.exists(ra): print('!! đã có', ra, '- bỏ qua'); continue
    if not DOI: print(f); continue
    im = Image.open(f); im.load()
    im = im.convert('RGBA' if im.mode in ('RGBA', 'LA', 'P') else 'RGB')
    mat = f.startswith(XEM) or not f.lower().endswith('.png')
    b = io.BytesIO()
    if mat:
        src = im; g = 'work/canh-dd/' + os.path.basename(f)[:-4] + '.png'   # nền cảnh: nén từ bản png gốc nếu còn (đỡ nén hai lần)
        if f.startswith('src/assets-goc/canh-dd/thu/nen-') and os.path.exists(g): src = Image.open(g).convert('RGB')
        assert src.size == im.size, f
        src.save(b, 'WEBP', quality=90, method=6)
    else:
        im.save(b, 'WEBP', lossless=True, exact=True, quality=100, method=4)
    lai = Image.open(io.BytesIO(b.getvalue())); lai.load()
    assert lai.size == im.size, f
    if not mat: assert np.array_equal(np.asarray(lai.convert(im.mode)), np.asarray(im)), 'lệch điểm ảnh: ' + f
    with open(ra, 'wb') as fh: fh.write(b.getvalue())
    truoc += os.path.getsize(f); sau += os.path.getsize(ra); n += 1
    os.remove(f)
print(f'đổi {n} ảnh: {truoc / 1e6:.1f} MB -> {sau / 1e6:.1f} MB')
