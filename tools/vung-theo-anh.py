# Đo chỗ ảnh đã thay đổi khi vẽ từng nơi (lam.png so với nen.png, trong vùng khoanh) -> điểm toạ độ thế giới, để node tools/vung-theo-anh.js chia lại ô đất theo đúng tranh.
#   python tools/vung-theo-anh.py  -> work/vung-diem.json {id: [[x,y],...]}
import json, glob, os, importlib.util, sys
import numpy as np
from PIL import Image
from scipy import ndimage as ndi
sys.argv = ['x']; s = importlib.util.spec_from_file_location('m', 'tools/quan-ve.py'); m = importlib.util.module_from_spec(s); s.loader.exec_module(m)
O = {}; BUOC = 5
for q in range(30):
    d = f'work/quan-{q}/'
    if not os.path.exists(d + 'lam.png'): continue
    B = json.load(open(d + 'bocuc.json', encoding='utf-8')); K = B['K']
    lam = np.asarray(Image.open(d + 'lam.png').convert('RGB'), np.int16); nen = np.asarray(Image.open(d + 'nen.png').convert('RGB'), np.int16)
    for f in glob.glob(d + 'ra/v*.json'):
        k = os.path.basename(f)[1:-5]
        if not k.isdigit() or not os.path.exists(d + f'ra/done-{k}'): continue
        v = json.load(open(f)); mn = d + f'ra/qv{q}-v{k}-mn.png'
        if not os.path.exists(mn): continue
        mk = np.asarray(Image.open(mn).convert('L'), np.float32) / 255; N = mk.shape[0]; x, y = v['x'], v['y']
        a = lam[y:y + N, x:x + N]; b = nen[y:y + N, x:x + N]; h, w = a.shape[:2]; mk = mk[:h, :w]
        df = ndi.gaussian_filter(np.abs(a - b).max(2).astype(np.float32), 2.5)
        ch = (df > 26) & (mk > 0.3); ch = ndi.binary_opening(ch, iterations=2)
        ys, xs = np.nonzero(ch[::BUOC, ::BUOC]); ys = ys * BUOC; xs = xs * BUOC
        if not len(xs): continue
        wx = (xs + x + K[0] * m.TS) / m.S2; wy = (ys + y + K[1] * m.TS) / m.S2
        O.setdefault(v['id'], []).extend([[round(float(p), 1), round(float(r), 1)] for p, r in zip(wx, wy)])
    print('quận', q, 'xong', flush=True)
json.dump({'buoc': BUOC, 'S2': m.S2, 'diem': O}, open('work/vung-diem.json', 'w'))
print('nơi', len(O))
