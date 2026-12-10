import sys;from PIL import Image,ImageFilter;import numpy as np
depth,out=sys.argv[1:3]
img=lambda x:Image.fromarray(np.clip(x,0,255).astype(np.uint8));arr=lambda i:np.asarray(i,float)
d0=arr(Image.open(depth).convert('L'));d=d0.copy();H,W=d.shape
yy,xx=np.mgrid[0:H,0:W]
def box(xa,xb,ya,yb,f=30.):return np.clip(np.minimum.reduce([(xx-xa)/f,(xb-xx)/f,(yy-ya)/f,(yb-yy)/f]),0,1)
# 1) 遠近底：把主樹幹（x 600–900、y≥330）用左右值內插抹掉，再大幅模糊 → 樹冠、遠景只有平滑的遠近
x0,x1=600,900
for y in range(330,H):
    k=min(1,(y-330)/120)
    l=d[y,x0-8:x0].mean();r=d[y,x1:x1+8].mean();d[y,x0:x1]=d[y,x0:x1]*(1-k)+np.linspace(l,r,x1-x0)*k
base=arr(img(d).filter(ImageFilter.GaussianBlur(28)))
# 2) 主樹幹：GPT 深度裡亮的部分，補洞後整塊當近景（整塊一起移，不變形）
m=np.clip((d0-185)/20,0,1)*box(610,890,250,H+100)*np.clip((yy-300)/140,0,1)
m=arr(img(m*255).filter(ImageFilter.MaxFilter(15)).filter(ImageFilter.MinFilter(15)).filter(ImageFilter.GaussianBlur(2)))/255
trunk=arr(img(d0).filter(ImageFilter.GaussianBlur(6)))
outd=base*(1-m)+np.maximum(base,trunk)*m
img(outd).save(out)
