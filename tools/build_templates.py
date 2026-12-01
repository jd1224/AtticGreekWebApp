import numpy as np, json, base64, subprocess, random, sys
from PIL import Image, ImageDraw, ImageFont
from skimage.morphology import skeletonize
FAM=['DejaVu Sans','DejaVu Serif','Liberation Sans','Liberation Serif','FreeSans','FreeSerif','GFS Porson','GFS Baskerville','Cardo','Comic Relief','Fira Sans','Roboto','Open Sans','Source Sans 3','Carlito']
def path(f):
    p=subprocess.run(['fc-match','-f','%{file}',f+':style=Regular'],capture_output=True,text=True).stdout
    return p
LO='αβγδεζηθικλμνξοπρστυφχψω'; UP='ΑΒΓΔΕΖΗΘΙΚΛΜΝΞΟΠΡΣΤΥΦΧΨΩ'
G=32;HI=128
def norm(img):  # img: bool array of ink at any res -> skeleton GxG
    ys,xs=np.nonzero(img)
    if len(xs)==0: return np.zeros((G,G),bool)
    crop=img[ys.min():ys.max()+1,xs.min():xs.max()+1]
    h,w=crop.shape;s=(HI-16)/max(h,w)
    nh,nw=max(1,int(round(h*s))),max(1,int(round(w*s)))
    im=Image.fromarray((crop*255).astype(np.uint8)).resize((nw,nh),Image.BILINEAR)
    can=np.zeros((HI,HI),np.uint8);oy,ox=(HI-nh)//2,(HI-nw)//2;can[oy:oy+nh,ox:ox+nw]=np.array(im)
    sk=skeletonize(can>100)
    return sk.reshape(G,HI//G,G,HI//G).max(axis=(1,3))
def glyph(ch,fp):
    f=ImageFont.truetype(fp,200);im=Image.new('L',(320,320),0);d=ImageDraw.Draw(im);d.text((40,20),ch,font=f,fill=255)
    return np.array(im)>128
def distort(img,rng):
    im=Image.fromarray((img*255).astype(np.uint8))
    a=rng.uniform(-12,12);sh=rng.uniform(-.25,.25);sx=rng.uniform(.8,1.2)
    im=im.rotate(a,resample=Image.BILINEAR,expand=True)
    w,h=im.size;im=im.transform((int(w*1.4),h),Image.AFFINE,(1/sx,sh,-w*0.2,0,1,0),resample=Image.BILINEAR)
    return np.array(im)>100
if __name__=='__main__':
    T={'lo':{},'up':{}};raw={'lo':{},'up':{}}
    fonts=[(f,path(f)) for f in FAM]
    for case,S in (('lo',LO),('up',UP)):
        for ch in S:
            T[case][ch]=[];raw[case][ch]=[]
            for f,fp in fonts:
                g=glyph(ch,fp);raw[case][ch].append(g)
                T[case][ch].append(norm(g))
    np.save('/home/claude/hw/raw.npy',raw,allow_pickle=True);np.save('/home/claude/hw/T.npy',T,allow_pickle=True)
    print('fonts',[p.split('/')[-1] for _,p in fonts])
