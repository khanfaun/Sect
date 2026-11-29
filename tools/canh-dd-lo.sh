cd /c/Users/My-PC/Downloads/demo/Sect; export PYTHONIOENCODING=utf-8
TRAN="inn tea tuu board taphoa laibuon tram camdo vay shop doilt ghost amhoi loidai thuongcac quanphu truyen"
TONG="sonmon nghisu nhiemvu tangkinh tubao danphong luyenkhi lieuthuong tinhthat dienvo linhdien linhthu truyen"
for b in tc dh nt tl bn; do python tools/canh-dd.py ct $b $TRAN; done
python tools/canh-dd.py ct chinh $TONG; python tools/canh-dd.py ct ma $TONG huyettri luyenhon
for b in chinh ma; do [ -f work/canh-dd/nen-$b-tong.done ] || { RES=1280 SO_MAU=2 python tools/canh-dd.py nen $b tong && touch work/canh-dd/nen-$b-tong.done; }; done
python tools/canh-dd.py xuat
echo HET
