# Vẽ hàng loạt công trình: bash tools/canh-dd-lo.sh <bộ…>   (tc dh nt tl bn chinh ma). Hình đã có trong work/canh-dd thì bỏ qua.
# Trước mỗi hình xem nhiệt độ card: từ 80°C thì DỪNG hẳn (ghi "DUNG-NONG"). Tạo tệp work/canh-dd/DUNG để dừng sau hình đang vẽ.
cd "$(dirname "$0")/.." || exit 1; export PYTHONIOENCODING=utf-8
TRAN="inn tea tuu board taphoa laibuon tram camdo vay shop doilt ghost amhoi loidai thuongcac quanphu truyen"
TONG="sonmon nghisu nhiemvu tangkinh tubao danphong luyenkhi lieuthuong tinhthat dienvo truyen"
for b in "$@"; do
  case $b in chinh) K="$TONG linhdien linhthu";; ma) K="$TONG huyettri luyenhon";; *) K="$TRAN";; esac
  for k in $K; do
    [ -f work/canh-dd/DUNG ] && { echo "DUNG-YEU-CAU"; exit 8; }
    [ -f work/canh-dd/ct-$b-$k.png ] && continue
    t=$(nvidia-smi --query-gpu=temperature.gpu --format=csv,noheader | head -1); [ "$t" -ge 80 ] && { echo "DUNG-NONG $t"; exit 9; }
    python -W ignore tools/canh-dd.py ct $b $k || { echo "DUNG-LOI $b $k"; exit 1; }
  done
  echo "XONG-BO $b"
done
echo "XONG-HET"
