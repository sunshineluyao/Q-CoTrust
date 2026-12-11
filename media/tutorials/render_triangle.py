"""Render the silent, 15-second room-game demonstration used on slide 18 (Pillow + ffmpeg)."""
import argparse
import math
from pathlib import Path
import subprocess
from PIL import Image, ImageDraw, ImageFont

W, H, FPS = 960, 540, 15
BG, PANEL, INK, SOFT = '#121B29', '#1D2D40', '#F6F5FB', '#B4C7D3'
TEAL, PURPLE, LINE = '#70E0CB', '#CEAAFA', '#526A7D'
ROOMS = {1:(141,354), 2:(440,354), 3:(290,184)}
EXITS = {1:(2,3), 2:(1,3), 3:(1,2)}
ANGLES = {1:0, 2:60, 3:120}

def font(size, bold=False):
    return ImageFont.truetype('DejaVuSans-Bold.ttf' if bold else 'DejaVuSans.ttf', size)

FONTS = {(s, b):font(s,b) for s,b in [(18,False),(19,False),(20,False),(21,True),(24,True),(28,True),(31,True)]}

def label(d, pos, text, size, color=INK, bold=False, anchor='la'):
    d.text(pos,text,font=FONTS[size,bold],fill=color,anchor=anchor)

def frame(t):
    im=Image.new('RGB',(W,H),BG); d=ImageDraw.Draw(im)
    label(d,(31,20),'QUANTUM 101   /   THREE-ROOM MEETING',18,TEAL)
    phase = 0 if t < 4 else (1 if t < 9 else 2)
    heads=['Start in rooms 1 and 2','00 swaps rooms','11 brings both to room 3']
    label(d,(30,56),heads[phase],31,bold=True)
    d.rounded_rectangle((24,117,543,455),14,fill=PANEL)
    d.rounded_rectangle((555,117,936,455),14,fill=PANEL)
    points=[ROOMS[j] for j in (1,2,3,1)];d.line(points,fill=LINE,width=5)
    for number,(x,y) in ROOMS.items():
        d.ellipse((x-27,y-27,x+27,y+27),fill=BG,outline=SOFT,width=2)
        label(d,(x,y),str(number),21,bold=True,anchor='mm')
    bit=0 if phase==1 else 1
    advance=0 if phase==0 else max(0,min(1,(t-(4 if phase==1 else 9)-0.25)/2.6))
    advance=advance**2*(3-2*advance)
    for room,side,color,glyph in [(1,-1,PURPLE,'A'),(2,1,TEAL,'B')]:
        start=ROOMS[room];end=ROOMS[EXITS[room][bit]]
        x=start[0]+advance*(end[0]-start[0]);y=start[1]+advance*(end[1]-start[1]);
        x+=side*18;y+=(29 if phase==1 and side==1 else -29)*math.sin(math.pi*advance)-32
        d.ellipse((x-15,y-15,x+15,y+15),fill=color,outline=BG,width=2)
        label(d,(x,y-1),glyph,18,BG,anchor='mm')
    for x,txt,col in [(67,'A starts in 1',PURPLE),(313,'B starts in 2',TEAL)]:label(d,(x,406),txt,19,col)
    label(d,(578,136),'Readouts at 60°',24,bold=True)
    delta=math.radians(ANGLES[1]-ANGLES[2]);same=(1+math.cos(delta))/4;diff=(1-math.cos(delta))/4
    for i,(bits,rate) in enumerate(zip(['00','01','10','11'],[same,diff,diff,same])):
        y=207+i*52;selected=(phase==1 and bits=='00') or (phase==2 and bits=='11');c=(TEAL if bits=='11' else PURPLE) if selected else '#748B9E'
        label(d,(578,y),bits,21,INK if selected else SOFT,True,'lm');d.rounded_rectangle((634,y-9,634+round(rate*435),y+9),5,fill=c)
        label(d,(896,y),'3/8' if abs(rate-3/8)<1e-8 else '1/8',20,INK,anchor='rm')
    label(d,(577,408),'Same bits: 3/4',19,SOFT)
    bottom=['Each must leave. Bit 0 selects the lower-numbered exit, bit 1 the higher.',
            'A goes to 2. B goes to 1. Passing each other earns zero.',
            'Only 11 meets from these starts. Meeting probability = 3/8.']
    label(d,(32,482),bottom[phase],20,TEAL)
    return im

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('output',type=Path);p.add_argument('--poster',type=Path);a=p.parse_args()
    if a.poster: frame(13).save(a.poster)
    args=['ffmpeg','-hide_banner','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-an','-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p','-movflags','+faststart',str(a.output)]
    with subprocess.Popen(args,stdin=subprocess.PIPE) as process:
        for i in range(15*FPS):process.stdin.write(frame(i/FPS).tobytes())
        process.stdin.close()
        if process.wait():raise SystemExit('ffmpeg failed')

if __name__=='__main__':main()
