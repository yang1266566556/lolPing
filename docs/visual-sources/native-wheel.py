"""Original README graphics; reproduce with Pillow. Run from any working directory.
Reads the existing, published bilingual renderer demonstrations. No new screenshot is claimed.
Fonts: Bahnschrift/Segoe UI/Consolas on Windows, with DejaVu fallbacks elsewhere.
"""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont,ImageOps
import math,os
root=Path(__file__).resolve().parents[2]; out=root/'docs/media'
def font(size,style='reg'):
    names={'reg':['segoeui.ttf','DejaVuSans.ttf'],'bold':['segoeuib.ttf','DejaVuSans-Bold.ttf'],'display':['bahnschrift.ttf','DejaVuSans-Bold.ttf'],'mono':['consola.ttf','DejaVuSansMono.ttf']}[style]
    for n in names:
        for d in [Path(os.environ.get('WINDIR','C:/Windows'))/'Fonts',Path('/usr/share/fonts/truetype/dejavu'),Path()]:
            try:return ImageFont.truetype(str(d/n),size)
            except OSError:pass
    raise SystemExit('A supported TrueType font is required')
def txt(dr,xy,s,size,color,style='reg'):
    dr.text(xy,s,font=font(size,style),fill=color,stroke_width=0)
paper='#eaf0e1';lime='#d9f251';coal='#182124';line='#546462';muted='#a7b8ae'
def frame(which,n):
    im=Image.open(out/('demo.zh-CN.gif' if which else 'demo.gif'));im.seek(n);return im.convert('RGB')
def hero(which,m=False):
    w,h=((720,705) if m else (1580,573));im=Image.new('RGB',(w,h),coal);d=ImageDraw.Draw(im)
    for y in range(0,h,7):
       d.line((0,y,w,y),fill='#1b2326',width=1)
    if m:
       xt,yt=31,26
       cx,cy,R=393,422,158
       d.polygon([(0,260),(w,225),(w,600),(0,632)],fill='#222c2e')
    else:
       xt,yt=49,33;cx,cy,R=1120,267,222
       d.polygon([(680,h),(850,0),(w,0),(w,h)],fill='#222c2e')
    # Trust the actual native renderer; crop rather than repaint the wheel. Track calibration marks are editorial.
    snap=frame(which,40); sc=snap.crop((44,39,360,355)).resize((2*R,2*R),Image.Resampling.LANCZOS)
    mask=Image.new('L',sc.size,0);ImageDraw.Draw(mask).ellipse((0,0,2*R-1,2*R-1),fill=255)
    im.paste(sc,(cx-R,cy-R),mask)
    d.ellipse((cx-R-9,cy-R-9,cx+R+9,cy+R+9),outline='#d0de88',width=2)
    d.arc((cx-R-14,cy-R-14,cx+R+14,cy+R+14),153,278,fill=lime,width=6)
    for i in range(120):
       t=math.pi*2*i/120; l=12 if i%10==0 else (7 if i%5==0 else 3)
       rad=R+20
       d.line((cx+math.cos(t)*rad,cy+math.sin(t)*rad,cx+math.cos(t)*(rad+l),cy+math.sin(t)*(rad+l)),fill='#94a783',width=2)
    d.line((xt,yt+12,xt+35,yt+12),fill=lime,width=6)
    txt(d,(xt+46,yt),'INPUT SYSTEMS  /  FIELD GUIDE',20 if m else 24,muted,'mono')
    if not m:
      txt(d,(xt-5,77),'lolPing',141,paper,'bold')
      txt(d,(xt,263),'Hold. Drag. Release.',50,lime,'display')
      txt(d,(xt,348),'A radial control for the desktop.',33,paper)
      txt(d,(xt,414),'ALT   /   OPTION                     SIGNAL WHEEL',18,muted,'mono')
      txt(d,(1355,107),'FIG. 01',17,lime,'mono');txt(d,(1355,137),'RENDERER',15,muted,'mono');txt(d,(1355,158),'FRAME 040',15,muted,'mono')
      d.line((1312,157,1346,124,1437,124),fill='#a2aca0',width=1)
    else:
      txt(d,(27,46),'lolPing',96,paper,'bold');txt(d,(32,175),'Hold. Drag. Release.',34,lime,'display')
    base=h-56
    d.rectangle((0,base,w,h),fill=lime)
    txt(d,(xt,base+14),'01   HOLD',20,'#172025','mono')
    txt(d,((w//3)+5,base+14),'02   AIM',20,'#172025','mono')
    txt(d,((w*2//3)+8,base+14),'03   RELEASE',20,'#172025','mono')
    for x in [w//3-17,w*2//3-17]: d.line((x,base+11,x-12,base+44),fill='#526444',width=2)
    im.save(out/('native-wheel'+('-zh' if which else '')+('-mobile' if m else '')+'.png'),optimize=True)
def strip(which):
    im=Image.new('RGB',(1392,396),'#171d21');d=ImageDraw.Draw(im)
    frames=[(0,'01','READY'),(40,'02','WHEEL'),(65,'03','MARKER')]
    for i,(f,idx,label) in enumerate(frames):
        x=20+i*459; col='#e3e9dc' if i<2 else lime
        sample=frame(which,f).crop((13,24,466,316)).resize((435,280),Image.Resampling.LANCZOS)
        im.paste(sample,(x,66));txt(d,(x,16),idx,24,lime,'mono');txt(d,(x+58,12),label,32,paper,'display')
        txt(d,(x+2,359),'RENDERER FRAME   '+str(f).zfill(3),17,muted,'mono')
        d.line((x,64,x+435,64),fill=col,width=3)
    im.save(out/('native-gesture'+('-zh' if which else '')+'.png'),optimize=True)
for which in [0,1]:
 for mobile in [False,True]:hero(which,mobile)
 strip(which)
