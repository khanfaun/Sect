# Hình rời (asset tách nền) cho địa điểm / icon, 2026-11-29.
#   Vẽ trên nền XANH LÁ đặc rồi tách nền bằng khoá màu (không còn quầng trắng như tách nền trắng):
#     python tools/hinh-roi.py ve <tên> "<mô tả>" [cỡ]      -> work/hinh-roi/<tên>-xanh.png, <tên>.png (RGBA)
#   Cách 2: giữ nguyên hình của ảnh nền trắng sẵn có, Qwen chỉ vẽ lại mép + nền thành xanh phẳng (mặt nạ độ mạnh), rồi khoá màu:
#     python tools/hinh-roi.py lai <ảnh vào> <tên>          -> work/hinh-roi/<tên>-lai-xanh.png, <tên>-lai.png
#   Chỉ tách lại (không vẽ):  python tools/hinh-roi.py tach <ảnh nền xanh> <ra.png>
#   SEED= đổi hạt giống. Cần ComfyUI ở 127.0.0.1:8000 (Qwen 2.1 bản đầy đủ).
import sys, os, importlib.util
import numpy as np
from PIL import Image
from scipy import ndimage as ndi

def tach_nen(a, giu_nho=0.002):
    """BƯỚC 1 — tách nền: chỉ tính độ trong (alpha) từ khoảng cách màu tới nền xanh, nền -> trong hẳn, bỏ đốm lẻ. Không đụng màu."""
    b = np.concatenate([a[:4].reshape(-1, 3), a[-4:].reshape(-1, 3), a[:, :4].reshape(-1, 3), a[:, -4:].reshape(-1, 3)])
    k = np.median(b, 0)                                    # màu nền thật (Qwen hay ra xanh hơi khác #00ff00)
    gx = a[..., 1] - np.maximum(a[..., 0], a[..., 2]); kx = k[1] - max(k[0], k[2])
    d = np.sqrt(((a - k) ** 2).sum(2))
    al = np.clip((d - 40) / 90, 0, 1)
    al = np.maximum(al, np.clip(1 - gx / max(kx * 0.55, 1), 0, 1) * (gx < kx * 0.55))
    al = ndi.gaussian_filter(al, 0.6)
    lab, n = ndi.label(al > 0.5)
    if n:
        sz = ndi.sum(np.ones_like(al), lab, range(1, n + 1)); keep = np.isin(lab, 1 + np.where(sz > al.size * giu_nho)[0])
        keep = ndi.binary_dilation(ndi.binary_fill_holes(keep), iterations=3); al = al * keep
    al = np.minimum(al, ndi.grey_erosion(al, size=(3, 3)) * 0.6 + al * 0.4)   # gọt một điểm ảnh rìa ngoài cùng
    al[al < 0.04] = 0
    return al, k

def khu_xanh(a, al, k):
    """BƯỚC 2 — khử xanh, CHỈ trên phần đã giữ lại sau khi tách nền (al > 0):
    điểm đặc (al ≥ 0,98): kênh xanh không vượt hẳn đỏ/lam (mực sepia không có xanh lá);
    điểm mép / nửa trong: lấy màu của điểm đặc gần nhất bên trong (không unmix, không hạ riêng kênh xanh -> không viền hồng tím),
    độ mềm của mép do độ trong (al) đảm nhận."""
    col = a.copy(); r, g, b = col[..., 0], col[..., 1], col[..., 2]
    col[..., 1] = np.minimum(g, np.maximum(r, b) * 0.98 + 6)
    dac = al >= 0.98
    if dac.any():
        _, (iy, ix) = ndi.distance_transform_edt(~dac, return_indices=True)
        mep = (al > 0) & ~dac
        col[mep] = col[iy[mep], ix[mep]]
    col[al <= 0] = 0
    return col

def tach_xanh(im, giu_nho=0.002):
    """Ảnh nền xanh -> RGBA: tách nền trước (tach_nen), rồi mới khử xanh trên phần còn lại (khu_xanh)."""
    a = np.asarray(im.convert('RGB'), np.float32)
    al, k = tach_nen(a, giu_nho)
    col = khu_xanh(a, al, k)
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
        cat_sat(tach_xanh(Image.open(A[1]))).save(A[2]); sys.exit()
    sys.argv = ['x']
    s = importlib.util.spec_from_file_location('m', 'tools/quan-ve.py'); m = importlib.util.module_from_spec(s); s.loader.exec_module(m)
    s = importlib.util.spec_from_file_location('lo', 'tools/quan-ve-lo.py'); lo = importlib.util.module_from_spec(s); s.loader.exec_module(lo)
    seed = int(os.environ.get('SEED', 41))
    if A[0] == 've':
        ten, mt = A[1], A[2]; res = int(A[3]) if len(A) > 3 else 768; REF = ('work/quan-5/ref-phong.png' if __import__('os').path.exists('work/quan-5/ref-phong.png') else 'src/assets-goc/dia-diem-roi/mau/ref-phong.webp'); lo.up(REF)
        ra = f'work/hinh-roi/{ten}-xanh.png'; lo.chay(m.wf(os.path.basename(REF), P_VE(mt), seed + len(ten), 'hr-' + ten, res=res), ra)
        cat_sat(tach_xanh(Image.open(ra))).save(f'work/hinh-roi/{ten}.png'); print(ten, 'xong', flush=True)
    elif A[0] == 'lai':
        # cách 2 (làm lại 2026-11-29): GIỮ NGUYÊN hình. Lấy hình từ ảnh nền trắng (tách thô), đặt lên nền xanh; Qwen chỉ vẽ lại dải mép + nền
        # (mặt nạ độ mạnh: trong thân hình ~0, dải mép ~0,8, nền 1) -> hình không đổi, nền/đất/bóng thành xanh phẳng, rồi khoá màu.
        vao, ten = A[1], A[2]; src = Image.open(vao).convert('RGB')
        th = np.asarray(m.tach(src))[..., 3].astype(np.float32) / 255
        than = ndi.binary_fill_holes(ndi.binary_opening(th > 0.6, iterations=2))
        lab, n = ndi.label(than)
        if n:
            sz = ndi.sum(np.ones_like(th), lab, range(1, n + 1)); than = np.isin(lab, 1 + np.where(sz > th.size * 0.002)[0])
        d_ngoai = ndi.distance_transform_edt(~than); d_trong = ndi.distance_transform_edt(than)
        manh = np.where(than, np.clip(0.8 - d_trong / 10, 0.04, 0.8), np.clip(0.8 + d_ngoai / 30, 0.8, 1.0))
        a = np.asarray(src, np.float32); xanh = np.array([0, 255, 0], np.float32)
        k = np.clip(d_trong / 3, 0, 1)[..., None] * than[..., None]
        pre = (a * k + xanh * (1 - k)).astype(np.uint8)
        tmp = f'work/hinh-roi/{ten}-lai-vao.png'; Image.fromarray(pre).save(tmp); lo.up(tmp)
        mk = f'work/hinh-roi/{ten}-lai-mn.png'; Image.fromarray((manh * 255).astype(np.uint8)).save(mk); lo.up(mk)
        P2 = ("Image 1: an ink illustration on a green background. Keep the illustration EXACTLY as it is, every line and color unchanged. "
              "Only clean up its outer edge so it sits crisply on a perfectly flat solid pure chroma-key green (#00FF00) background: no ground, no soil, no grass, no shadow, no mist.")
        w = m.wf(os.path.basename(tmp), P2, seed, 'hrl-' + ten, mask=os.path.basename(mk), res=max(src.size))
        ra = f'work/hinh-roi/{ten}-lai-xanh.png'; lo.chay(w, ra)
        cat_sat(tach_xanh(Image.open(ra))).save(f'work/hinh-roi/{ten}-lai.png'); print(ten, 'lai xong', flush=True)
