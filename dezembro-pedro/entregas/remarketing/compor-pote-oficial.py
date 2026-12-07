from PIL import Image, ImageFilter, ImageDraw
import numpy as np, sys
def clean_sleep(f):
    a=np.array(Image.open(f).convert('RGBA')).astype(int)
    r,g,b,al=a[...,0],a[...,1],a[...,2],a[...,3]
    navy=(b>r+25)&(b>35)&(al>200)
    out=a.copy(); out[...,3]=0
    for y in range(a.shape[0]):
        xs=np.where(navy[y])[0]
        if len(xs)>20: x0,x1=xs.min(),xs.max(); out[y,x0:x1+1,3]=al[y,x0:x1+1]
    im=Image.fromarray(out.astype('uint8'),'RGBA')
    m=im.getchannel('A').filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(1)); im.putalpha(m)
    return im.crop(im.getbbox())
def clean_tetra(f):
    a=np.array(Image.open(f).convert('RGBA')); a[a[...,3]<200,3]=0
    im=Image.fromarray(a); al=np.array(im.getchannel('A'))
    xs=np.where((al>0).sum(0)>50)[0]; ys=np.where((al>0).sum(1)>30)[0]
    im=im.crop((xs.min(),ys.min(),xs.max()+1,ys.max()+1))
    m=im.getchannel('A').filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(1)); im.putalpha(m); return im
def premul_resize(c,size):
    a=np.array(c).astype(float); al=a[...,3:4]/255; a[...,:3]*=al
    q=np.array(Image.fromarray(a.astype('uint8'),'RGBA').resize(size,Image.LANCZOS)).astype(float)
    al=q[...,3:4]/255; q[...,:3]=np.where(al>0,q[...,:3]/np.maximum(al,1e-3),0); q=np.clip(q,0,255)
    q[...,3]=np.where(q[...,3]<12,0,q[...,3]); return Image.fromarray(q.astype('uint8'),'RGBA')
def place(bgf, cut, cx, bottom, h, out, glow=None):
    bg=Image.open(bgf).convert('RGBA').resize((1080,1350),Image.LANCZOS)
    w=round(cut.width*h/cut.height); c=premul_resize(cut,(w,h)); x=int(cx-w/2); y=int(bottom-h)
    if glow:
        g=Image.new('RGBA',bg.size,(0,0,0,0)); ImageDraw.Draw(g).ellipse((cx-w*0.8,y+h*0.1,cx+w*0.8,bottom+60),fill=glow); bg.alpha_composite(g.filter(ImageFilter.GaussianBlur(90)))
    sh=Image.new('L',bg.size,0); sh.paste(c.getchannel('A').point(lambda v:v*90//255),(x+14,y+22)); sh=sh.filter(ImageFilter.GaussianBlur(22))
    shl=Image.new('RGBA',bg.size,(0,0,0,0)); shl.putalpha(sh); bg.alpha_composite(shl); bg.alpha_composite(c,(x,y)); bg.convert('RGB').save(out,quality=92)
if __name__=='__main__':
    place('bg06.png',clean_sleep('sleep-mkp.png'),540,1125,570,'r06.jpg',glow=(130,120,240,150))
    place('bg08.png',clean_tetra('tetra-mkp.png'),770,1095,760,'r08.jpg')
    a=Image.open('r06.jpg'); b=Image.open('r08.jpg'); s=Image.new('RGB',(2160,1350)); s.paste(a,(0,0)); s.paste(b,(1080,0)); s.resize((1600,1000)).save('par.jpg',quality=88)
