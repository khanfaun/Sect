# Bản đồ độ sâu của bản đồ gốc (chưa đặt công trình) bằng Qwen 2.1, để biết tiền cảnh / hậu cảnh khi đặt hình rời (2026-11-29).
#   python tools/do-sau.py [res]      -> work/tien-canh/do-sau-qwen.png (trắng = gần / nhô cao, đen = xa / mặt đất thấp)
#   TT=1 python tools/do-sau.py [res] -> work/tien-canh/tt-qwen.png: CHỈ trắng / đen (trắng = vật đứng nhô lên, đen = mặt đất, nước, giấy)
import sys, os, importlib.util
from PIL import Image
res = int(sys.argv[1]) if len(sys.argv) > 1 else 1536; sys.argv = ['x']
def nap(t, p):
    s = importlib.util.spec_from_file_location(t, p); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
m = nap('m', 'tools/quan-ve.py'); lo = nap('lo', 'tools/quan-ve-lo.py')
src = 'work/tien-canh/goc.png'
Image.open('src/assets-goc/ban-do/Hidden-map - Backup.webp').convert('RGB').resize((3072, 1728), Image.LANCZOS).save(src); lo.up(src)
P = ("Convert image 1 into an accurate grayscale DEPTH MAP of exactly the same scene, perfectly aligned pixel for pixel with image 1. "
     "Brightness = how close each point is to the viewer looking down at the map: tall things standing up (trees, rocks, mountain peaks, cliffs, ridges) are bright white to light grey, "
     "flat ground, plains, paper and water surfaces are dark grey to black. Every single tree, rock, hill and mountain outline of image 1 must appear at the same place with the same shape. "
     "Smooth depth gradients, grayscale only, no colors, no lines of ink, no text, no frame decorations.")
TT = os.environ.get('TT') == '1'
if TT:
    P = ("Make a segmentation STENCIL of image 1: a completely BLACK image (#000000) on which every tree, forest, rock, hill, mountain, cliff and the floating island "
         "of image 1 is filled as a SOLID FLAT WHITE SHAPE (#FFFFFF), like a cut-paper silhouette, at exactly the same place and with exactly the same outline as in image 1. "
         "The plains, fields, paths, rivers, lakes, sea, paper, clouds and the frame are all solid black. "
         "It is NOT a drawing: no lines, no ink strokes, no outlines, no details inside the shapes, no grey, no gradients — only flat white blobs on flat black.")
ra = 'work/tien-canh/tt-qwen.png' if TT else 'work/tien-canh/do-sau-qwen.png'
w = m.wf(os.path.basename(src), P, int(os.environ.get('SEED', 7)), 'tt' if TT else 'do-sau', res=res)
lo.chay(w, ra); print('xong', Image.open(ra).size, flush=True)
