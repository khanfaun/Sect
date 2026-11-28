# Hình rời (asset tách nền) cho địa điểm / icon, 2026-11-29.
#   Vẽ trên nền XANH LÁ đặc rồi tách nền bằng khoá màu (không còn quầng trắng như tách nền trắng):
#     python tools/hinh-roi.py ve <tên> "<mô tả>" [cỡ]      -> work/hinh-roi/<tên>-xanh.png, <tên>.png (RGBA)
#   Cách 2: một lượt Qwen nữa vẽ lại ảnh sẵn có lên nền xanh (nhấn mạnh không nền, không đất), rồi khoá màu:
#     python tools/hinh-roi.py lai <ảnh vào> <tên>          -> work/hinh-roi/<tên>-lai-xanh.png, <tên>-lai.png
#   Chỉ tách lại (không vẽ):  python tools/hinh-roi.py tach <ảnh nền xanh> <ra.png>
#   SEED= đổi hạt giống. Cần ComfyUI ở 127.0.0.1:8000 (Qwen 2.1 bản đầy đủ).
import sys, os, importlib.util
import numpy as np
from PIL import Image
from scipy import ndimage as ndi

def tach_xanh(im, giu_nho=0.002):
    """Khoá nền xanh -> RGBA. Màu nền ước từ viền ảnh; độ trong theo khoảng cách màu tới nền (mép mềm),
    khử ánh xanh hắt lên mép (despill) và tách màu nền khỏi điểm ảnh nửa trong (unmix), bỏ đốm lẻ."""
    a = np.asarray(im.convert('RGB'), np.float32); H, W, _ = a.shape
    b = np.concatenate([a[:4].reshape(-1, 3), a[-4:].reshape(-1, 3), a[:, :4].reshape(-1, 3), a[:, -4:].reshape(-1, 3)])
    k = np.median(b, 0)                                    # màu nền thật (Qwen hay ra xanh hơi khác #00ff00)
    r, g, bl = a[..., 0], a[..., 1], a[..., 2]
    gx = g - np.maximum(r, bl)                             # độ "xanh trội": nền ~ cao, mực nâu / đen ~ âm
    kx = k[1] - max(k[0], k[2])
    d = np.sqrt(((a - k) ** 2).sum(2))                     # khoảng cách màu tới nền
    al = np.clip((d - 40) / 90, 0, 1)                      # gần nền -> trong; xa -> đục
    al = np.maximum(al, np.clip(1 - gx / max(kx * 0.55, 1), 0, 1) * (gx < kx * 0.55))  # không xanh trội -> đục
    al = ndi.gaussian_filter(al, 0.6)
    # bỏ đốm lẻ (giữ các mảng lớn)
    lab, n = ndi.label(al > 0.5)
    if n:
        sz = ndi.sum(np.ones_like(al), lab, range(1, n + 1)); keep = np.isin(lab, 1 + np.where(sz > al.size * giu_nho)[0])
        keep = ndi.binary_dilation(ndi.binary_fill_holes(keep), iterations=3); al = al * keep
    # unmix: điểm ảnh nửa trong = al*màu + (1-al)*nền  ->  màu = (c - (1-al)*nền)/al
    am = np.maximum(al, 0.05)[..., None]
    col = np.clip((a - (1 - am) * k) / am, 0, 255)
    # despill: không để kênh xanh vượt quá trung bình đỏ-lam (mực sepia không có xanh lá)
    lim = np.maximum(col[..., 0], col[..., 2]) * 0.98 + 6
    col[..., 1] = np.minimum(col[..., 1], lim)
    # dải mép (≤10 điểm ảnh tới chỗ trong): cỏ / đất ánh xanh mô hình hay vẽ thêm quanh đế -> kéo về sắc nâu giấy (xanh ≤ đỏ)
    mep = ndi.distance_transform_edt(al > 0.5) < 10
    col[..., 1] = np.where(mep, np.minimum(col[..., 1], col[..., 0] * 0.9), col[..., 1])
    return Image.fromarray(np.dstack([col, al * 255]).astype(np.uint8))

def cat_sat(im, nguong=20):
    bb = im.getchannel('A').point(lambda v: 255 if v > nguong else 0).getbbox()
    return im.crop(bb) if bb else im

XANH = ("on a perfectly flat solid pure chroma-key green background (#00FF00) filling the whole image edge to edge. "
        "NO background scenery, NO ground, NO grass, NO shadow on the ground, NO mist, NO clouds, NO frame, NO text: only the subject floating on flat green.")
P_VE = lambda t: ("Image 1 is a sample of an antique hand-painted Chinese fantasy world map. Paint ONE single small isolated illustration in exactly the same style: "
                  "bold confident brown-black ink outlines, dark ink wash shading, warm sepia tones, like the buildings on that map. Subject: " + t +
                  ". Seen from the front and slightly above. Centered, complete, nothing cut off, " + XANH)
P_LAI = ("Keep the main subject of image 1 EXACTLY the same: same drawing, same ink lines, same colors, same shape and position. "
         "Remove absolutely everything else: delete the white paper, the ground, the soil splashes, the grass, the shadows and any mist around it. "
         "Place the subject " + XANH)

if __name__ == '__main__':
    A = sys.argv[1:]; os.makedirs('work/hinh-roi', exist_ok=True)
    if A and A[0] == 'tach':
        tach_xanh(Image.open(A[1])).save(A[2]); sys.exit()
    sys.argv = ['x']
    s = importlib.util.spec_from_file_location('m', 'tools/quan-ve.py'); m = importlib.util.module_from_spec(s); s.loader.exec_module(m)
    s = importlib.util.spec_from_file_location('lo', 'tools/quan-ve-lo.py'); lo = importlib.util.module_from_spec(s); s.loader.exec_module(lo)
    seed = int(os.environ.get('SEED', 41))
    if A[0] == 've':
        ten, mt = A[1], A[2]; res = int(A[3]) if len(A) > 3 else 768; REF = 'work/quan-5/ref-phong.png'; lo.up(REF)
        ra = f'work/hinh-roi/{ten}-xanh.png'; lo.chay(m.wf(os.path.basename(REF), P_VE(mt), seed + len(ten), 'hr-' + ten, res=res), ra)
        cat_sat(tach_xanh(Image.open(ra))).save(f'work/hinh-roi/{ten}.png'); print(ten, 'xong', flush=True)
    elif A[0] == 'lai':
        vao, ten = A[1], A[2]; src = Image.open(vao)
        if src.mode == 'RGBA':                              # ảnh đã tách: đặt lên nền trắng làm ảnh vào
            bg = Image.new('RGB', src.size, 'white'); bg.paste(src, mask=src.getchannel('A')); src = bg
        tmp = f'work/hinh-roi/{ten}-lai-vao.png'; src.convert('RGB').save(tmp); lo.up(tmp)
        ra = f'work/hinh-roi/{ten}-lai-xanh.png'; lo.chay(m.wf(os.path.basename(tmp), P_LAI, seed, 'hrl-' + ten, res=768), ra)
        cat_sat(tach_xanh(Image.open(ra))).save(f'work/hinh-roi/{ten}-lai.png'); print(ten, 'lai xong', flush=True)
