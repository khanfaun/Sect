# Ảnh nút Bế quan trên bản đồ (người dùng 2026-12-09: đổi ảnh, nổi bật hơn): ghép từ ảnh có sẵn,
# vầng sáng vàng (ch-glow-gold) + đài sen (it-sen) + người ngồi thiền (nv-young-tc1-den-bui). Ra src/assets/ui/it-be-quan.webp
from PIL import Image
U='src/assets/ui/'; N=240
out=Image.new('RGBA',(N,N),(0,0,0,0))
g=Image.open(U+'ch-glow-gold.webp').convert('RGBA').resize((N,N),Image.LANCZOS); out.alpha_composite(g)
sen=Image.open(U+'it-sen.webp').convert('RGBA'); bb=sen.getbbox(); sen=sen.crop(bb)
w=int(N*.8); sen=sen.resize((w,int(sen.height*w/sen.width)),Image.LANCZOS)
nv=Image.open('src/assets/nv/nv-young-tc1-den-bui.webp').convert('RGBA'); nv=nv.crop(nv.getbbox())
h=int(N*.76); nv=nv.resize((int(nv.width*h/nv.height),h),Image.LANCZOS)
ys=N-sen.height-int(N*.02); out.alpha_composite(sen,((N-sen.width)//2,ys))
out.alpha_composite(nv,((N-nv.width)//2,max(0,ys+int(sen.height*.45)-nv.height)))
out.save(U+'it-be-quan.webp','WEBP',quality=88,method=6); print(out.size)
