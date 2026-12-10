"""森林深度圖平滑：python tools/fixdepth-forest.py <GPT 深度圖> <輸出> ["[((xa,xb),(ya,yb),門檻),...]"]
   原則（同 fixdepth-sakura.py）：近景樹幹整塊當近景（一起移、不變形）；其他地方（樹冠、蕨類、青苔、溪面）
   用「抹掉樹幹後的大幅模糊」當平滑的遠近底，滑鼠移動時才不會像液化。
   樹幹範圍依實際圖片寫死：橫式 = assets/forest/scene.jpg（2026-12 定稿那張）。"""
import sys;from PIL import Image,ImageFilter;import numpy as np
depth,out=sys.argv[1:3]
img=lambda x:Image.fromarray(np.clip(x,0,255).astype(np.uint8));arr=lambda i:np.asarray(i,float)
d0=arr(Image.open(depth).convert('L'));H,W=d0.shape
yy,xx=np.mgrid[0:H,0:W]
def box(xa,xb,ya,yb,f=24.):return np.clip(np.minimum.reduce([(xx-xa)/f,(xb-xx)/f,(yy-ya)/f,(yb-yy)/f]),0,1)
# 近景樹幹：(x 範圍, y 範圍, 深度門檻[, 上限])；深度比門檻亮（且不超過上限，排除擋在前面的枝葉）的部分才算樹幹
TRUNKS=[
  ((530,682),(-100,600),86),     # 中左的大杉（和背後的霧只差約 15 級，門檻要貼近）
  ((610,850),(470,640),145),     # 長樹苗的老樹頭
  ((1078,W+100),(-100,780),190)] # 右側兩根巨杉；根盤以下交給平滑底，免得蕨類的細節跟著動
if len(sys.argv)>3:TRUNKS=eval(sys.argv[3])   # 直式圖的樹幹範圍另外傳入
m=np.zeros_like(d0)
for t in TRUNKS:
  (xa,xb),(ya,yb),th=t[:3];hi=t[3] if len(t)>3 else 999
  m=np.maximum(m,np.clip((d0-th)/8,0,1)*np.clip((hi-d0)/8,0,1)*box(xa,xb,ya,yb))
m=arr(img(m*255).filter(ImageFilter.MaxFilter(15)).filter(ImageFilter.MinFilter(15)).filter(ImageFilter.GaussianBlur(2)))/255
# 1) 遠近底：樹幹的位置用周圍的值補（normalized convolution），再大幅模糊
w=1-m;bl=lambda a,r:arr(img(a).filter(ImageFilter.GaussianBlur(r)))
num=bl(d0*w,40);den=bl(w*255,40)/255
fill=np.where(den>.02,num/np.maximum(den,.02),d0)
base=bl(d0*w+fill*m,28)
# 2) 樹幹：GPT 深度本身（輕模糊），整塊當近景
trunk=bl(d0,5)
img(base*(1-m)+np.maximum(base,trunk)*m).save(out)
