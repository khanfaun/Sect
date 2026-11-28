# liệt kê nơi đã vẽ nằm trên vách / sườn dốc (đo trên ảnh trước khi vẽ): python tools/tim-vach.py <q...>
import sys,glob,os,json,re,importlib.util,numpy as np
from PIL import Image
s=importlib.util.spec_from_file_location('pm','tools/phac-mau.py');pm=importlib.util.module_from_spec(s);s.loader.exec_module(pm)
for q in sys.argv[1:]:
    d=f'work/quan-{q}/ra/'
    for f in sorted(glob.glob(d+'v*.json')):
        if not re.fullmatch(r'v\d{3}\.json',os.path.basename(f)):continue
        k=os.path.basename(f)[1:4];v=json.load(open(f));g=d+f'qv{q}-v{k}-goc.png';mn=d+f'qv{q}-v{k}-mn.png'
        if not(os.path.exists(g) and os.path.exists(mn)):continue
        mk=np.asarray(Image.open(mn).convert('L'))>128;ys,xs=np.nonzero(mk)
        if not len(xs):continue
        bw,bh=xs.max()-xs.min(),ys.max()-ys.min();box=(xs.min()+bw*.12,ys.min()+bh*.1,xs.max()-bw*.12,ys.max()-bh*.06)
        print(q,k,v['id'],round(pm.do_doc(Image.open(g),box),2))
