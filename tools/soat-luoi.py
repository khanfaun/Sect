# lưới soát nhanh: chỉ ảnh kết quả từng nơi, có ghi số khung. python tools/soat-luoi.py <q> <thư mục ra>
import sys,glob,os,json
from PIL import Image,ImageDraw
q=sys.argv[1];B={n['id']:n['t'] for n in json.load(open(f'work/quan-{q}/bocuc.json',encoding='utf-8'))['noi']};fs=sorted(f for f in glob.glob(f'work/quan-{q}/so-*.png') if os.path.basename(f)[3:-4].isdigit());C=5;T=300
ims=[]
for f in fs:
    a=Image.open(f);w,h=a.size;r=a.crop((2*w//3,0,w,h));s=T/max(r.size);r=r.resize((int(r.width*s),int(r.height*s)))
    c=Image.new('RGB',(T,T),'white');c.paste(r,((T-r.width)//2,(T-r.height)//2));k=os.path.basename(f)[3:-4];i_=json.load(open(f'work/quan-{q}/ra/v{k}.json'))['id'];ImageDraw.Draw(c).text((4,4),f'{k} {B[i_]} {i_}',fill='red');ims.append(c)
for i in range(0,len(ims),C*3):
    g=ims[i:i+C*3];R=(len(g)+C-1)//C;o=Image.new('RGB',(C*(T+4),R*(T+4)),'white')
    for j,c in enumerate(g):o.paste(c,((j%C)*(T+4),(j//C)*(T+4)))
    o.save(f'{sys.argv[2]}/luoi-{q}-{i//(C*3)}.png');print(f'luoi-{q}-{i//(C*3)}.png',len(g))
