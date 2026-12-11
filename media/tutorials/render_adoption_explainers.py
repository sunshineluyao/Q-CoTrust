"""Render three short teaching animations using the published Q-CoTrust examples."""
import argparse
from pathlib import Path
import math
import subprocess
from functools import lru_cache
from PIL import Image, ImageDraw, ImageFont

BG,INK,TEAL,PLUM,RUST="#FAF7FA","#302439","#00685C","#684A79","#875038"
@lru_cache(maxsize=40)
def font(size,bold):
    file=Path("/usr/share/fonts/truetype/artifacts/dm-sans")/("DMSans_700Bold.ttf" if bold else "DMSans_400Regular.ttf")
    return ImageFont.truetype(str(file) if file.exists() else ("DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf"),size)
def label(d,xy,t,size,color=INK,bold=False,anchor="lm"):
    d.text(xy,t,fill=color,font=font(size,bold),anchor=anchor)
def roles(d,t):
    step=min(2,int(t/3))
    rows=[("A","Plan","Which local rule?"),("I","Supply","Is a usable pair available?"),("T","Oversight","Use it, fall back, or review?")]
    for i,(tag,title,question) in enumerate(rows):
        y=37+i*155
        bg=("#DBEFE7","#E3EEF5","#EDE4F3")[i]
        d.rounded_rectangle((24,y,935,y+137),20,fill=bg,outline=PLUM if i==step else None,width=5)
        d.ellipse((50,y+30,125,y+105),fill=(TEAL,"#215D80",PLUM)[i])
        label(d,(87,y+68),tag,42,"white",True,"mm")
        label(d,(150,y+45),title,41,INK,True)
        label(d,(150,y+99),question,35,INK)
def price(d,t):
    loss=2.10; swing=4.10
    pair_fee=.1*min(1,max(0,(t-1.3)/4.6))
    net=[swing*.75-loss,swing*(1+1/math.sqrt(2))/2-loss-pair_fee,swing*.96-loss-.5]
    best=net.index(max(net))
    label(d,(35,57),"Which route pays?",56,PLUM,True)
    label(d,(36,130),f"Illustrative pair fee: {pair_fee:.2f} points",38,INK)
    for i,(name,score) in enumerate(zip(("Local plan","Pair","Review"),net)):
        y=210+i*91
        label(d,(35,y),name,41,INK,True)
        width=round(465*score/1.5)
        d.rounded_rectangle((270,y-21,270+width,y+21),9,fill=TEAL if i==best else "#C6B9CB")
        if i==best:label(d,(735,y),"best",36,TEAL,True)
    label(d,(36,496),"Bar length = expected net points per case",34)
def results(d,t):
    shown=min(90,round(90*max(0,t)/4.5))
    label(d,(36,43),"One dot = one simulated setting",41,PLUM,True)
    for i in range(90):
        row,col=divmod(i,15);x=47+60*col;y=110+61*row
        c=TEAL if i<9 else (RUST if i<33 else "#ADA4B3")
        if i<shown:
            if i<9:d.ellipse((x-19,y-19,x+19,y+19),fill=c)
            elif i<33:d.rounded_rectangle((x-18,y-18,x+18,y+18),5,fill=c)
            else:d.ellipse((x-17,y-17,x+17,y+17),outline=c,width=6)
        else:d.ellipse((x-17,y-17,x+17,y+17),outline="#E3DDE5",width=3)
    label(d,(36,494),"9 full system",29,TEAL,True)
    label(d,(317,494),"24 classical",29,RUST,True)
    label(d,(624,494),"57 uncertain",29,"#6B6273",True)
def render(folder,name,func,sec):
    args=["ffmpeg","-v","error","-y","-f","rawvideo","-s","960x540","-pix_fmt","rgb24","-r","15","-i","-","-c:v","libx264","-threads","2","-crf","17","-preset","veryfast","-pix_fmt","yuv420p",str(folder/(name+".mp4"))]
    with subprocess.Popen(args,stdin=subprocess.PIPE) as p:
        for i in range(round(15*sec)):
            im=Image.new("RGB",(960,540),BG);func(ImageDraw.Draw(im),i/15);p.stdin.write(im.tobytes())
            if i==round(15*(5.2 if name=="adoption-results" else .50)):im.save(folder/(name+"-poster.png"))
        p.stdin.close()
        if p.wait():raise RuntimeError("FFmpeg could not finish "+name)
if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument("output",type=Path);path=parser.parse_args().output;path.mkdir(parents=True,exist_ok=True)
    for n,f,s in [("ai",roles,9.5333333333),("adoption-price",price,8),("adoption-results",results,8)]:render(path,n,f,s)
