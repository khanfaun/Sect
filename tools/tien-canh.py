# Mặt nạ tiền cảnh của bản đồ gốc (Hidden-map - Backup, chưa đặt công trình) + ghép hình rời có bị tiền cảnh che (2026-11-29).
#   Mặt nạ trắng = vật đứng nhô lên (cây, đá, núi, vách); mỗi điểm trắng còn có "chân" = dòng thấp nhất của khối đó theo cột.
#   Khi đặt một hình rời có chân ở dòng y: chỗ nào của hình trùm lên điểm trắng có chân THẤP HƠN y (đứng trước hình) thì cắt bỏ.
#   Hai cách lấy mặt nạ:
#     anh : đo thẳng từ ảnh (khối mực đặc + nhiều vân), như phac-mau.tien_canh
#     sau : từ bản đồ độ sâu Qwen vẽ (tools/do-sau.py): chỗ sáng hơn mặt đất quanh nó
#     tt  : Qwen vẽ thẳng mặt nạ chỉ trắng / đen (TT=1 tools/do-sau.py)
#     ket : phần chung của hai cách trên (độ sâu cho khối trọn, ảnh loại bãi đất bằng)
#   python tools/tien-canh.py mat [anh|sau|tt|ket]     -> work/tien-canh/mask-<cách>.png (+ -xem.jpg phủ đỏ lên bản đồ)
import sys, os, json
import numpy as np
from PIL import Image
from scipy import ndimage as ndi
Image.MAX_IMAGE_PIXELS = None
GOC = 'src/assets-goc/ban-do/Hidden-map - Backup.webp'; WW, WH = 3556, 2000

def chan_cua(blob):
    """Chân của từng điểm trắng: dòng thấp nhất của đoạn trắng liền theo cột chứa nó (-1 nếu không trắng)."""
    H, W = blob.shape; chan = np.full((H, W), -1, np.int32); b = np.full(W, -1, np.int32)
    for y in range(H - 1, -1, -1):
        r = blob[y]; b = np.where(r, np.where(b >= 0, b, y), -1); chan[y] = b
    return chan

def mat_anh(g):
    L = g @ np.array([.299, .587, .114], np.float32)
    toi = np.clip((140 - ndi.gaussian_filter(L, 3)) / 50, 0, 1); tex = ndi.gaussian_filter(np.abs(L - ndi.gaussian_filter(L, 2)), 4)
    blob = ndi.binary_opening(ndi.gaussian_filter(toi, 5) * np.clip(tex / 6, 0, 1.5) > 0.35, iterations=max(2, g.shape[0] // 400))
    return ndi.binary_closing(blob, iterations=3)

def mat_sau(size, nguong=14):
    d = np.asarray(Image.open('work/tien-canh/do-sau-qwen.png').convert('L'), np.float32)
    nho = ndi.zoom(d, 0.25, order=1)
    nen = ndi.gaussian_filter(ndi.grey_opening(nho, size=(25, 25)), 4)     # mặt đất = đáy cục bộ của độ sâu (bỏ các vật nhô)
    nen = ndi.zoom(nen, (d.shape[0] / nen.shape[0], d.shape[1] / nen.shape[1]), order=1)[:d.shape[0], :d.shape[1]]
    nho_len = np.asarray(Image.fromarray(np.clip(d - nen, 0, 255).astype(np.uint8)).resize(size, Image.LANCZOS), np.float32)
    blob = nho_len > nguong                   # nhô hơn mặt đất quanh đó
    blob = ndi.binary_opening(blob, iterations=2); return ndi.binary_closing(blob, iterations=3)

def nap_mat(cach):
    m = np.asarray(Image.open(f'work/tien-canh/mask-{cach}.png').convert('L')) > 127
    return m, chan_cua(m)

def ghep(nen, hinh, cx, chan_y, rong, blob, chan, le=6):
    """Dán hình rời (RGBA) lên ảnh nền (RGB, cùng hệ toạ độ với mặt nạ): tâm ngang cx, chân hình ở dòng chan_y, rộng `rong` điểm ảnh.
    Cắt chỗ tiền cảnh đứng trước (chân khối > chan_y + le). Trả về ảnh mới và phần trăm hình bị che."""
    h = hinh.resize((int(rong), int(rong * hinh.height / hinh.width)), Image.LANCZOS); w, hh = h.size
    x0, y0 = int(cx - w / 2), int(chan_y - hh); a = np.asarray(h, np.float32) / 255
    H, W = blob.shape; xa, ya, xb, yb = max(0, x0), max(0, y0), min(W, x0 + w), min(H, y0 + hh)
    sub_b = blob[ya:yb, xa:xb]; sub_c = chan[ya:yb, xa:xb]
    che = ndi.gaussian_filter((sub_b & (sub_c > chan_y + le)).astype(np.float32), 1.0)
    al = a[ya - y0:yb - y0, xa - x0:xb - x0, 3]; al2 = al * (1 - che)
    out = np.asarray(nen, np.float32).copy(); reg = out[ya:yb, xa:xb]
    rgb = a[ya - y0:yb - y0, xa - x0:xb - x0, :3] * 255
    out[ya:yb, xa:xb] = reg * (1 - al2[..., None]) + rgb * al2[..., None]
    pt = float((al - al2).sum() / max(al.sum(), 1)) * 100
    return Image.fromarray(out.clip(0, 255).astype(np.uint8)), pt

if __name__ == '__main__' and len(sys.argv) > 1 and sys.argv[1] == 'mat':
    cach = sys.argv[2] if len(sys.argv) > 2 else 'anh'
    G = Image.open(GOC).convert('RGB'); g = np.asarray(G, np.float32)
    if cach == 'anh': blob = mat_anh(g)
    elif cach == 'sau': blob = mat_sau(G.size)
    elif cach == 'tt':   # Qwen vẽ thẳng mặt nạ trắng / đen (TT=1 tools/do-sau.py): chỉ cần ngưỡng giữa + dọn đốm
        q = np.asarray(Image.open('work/tien-canh/tt-qwen.png').convert('L').resize(G.size, Image.LANCZOS), np.float32)
        blob = ndi.binary_closing(ndi.binary_opening(q > 128, iterations=2), iterations=2)
    else:  # ket: độ sâu nói "nhô lên", ảnh nói "có vật vẽ" (mở rộng 12 điểm ảnh để lấp khối) -> bỏ bãi đất bằng độ sâu tô nhầm
        blob = mat_sau(G.size) & ndi.binary_dilation(mat_anh(g), iterations=12); blob = ndi.binary_fill_holes(ndi.binary_closing(blob, iterations=2))
    Image.fromarray((blob * 255).astype(np.uint8)).save(f'work/tien-canh/mask-{cach}.png')
    xem = g.copy(); xem[blob] = xem[blob] * 0.5 + np.array([220, 30, 30]) * 0.5
    Image.fromarray(xem.astype(np.uint8)).resize((2064, 1152), Image.LANCZOS).save(f'work/tien-canh/mask-{cach}-xem.jpg', quality=85)
    print(cach, 'trắng', round(blob.mean() * 100, 1), '%', flush=True)
