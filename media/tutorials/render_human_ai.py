"""Draw one possible local-measurement path through ClaimVerify (Pillow and FFmpeg)."""
import argparse
from pathlib import Path
import subprocess
from PIL import Image, ImageDraw, ImageFont

W, H, FPS = 960, 540, 15
BG, PANEL, TEXT, MUTED = '#121B29', '#213046', '#F6F4FA', '#C2D0DB'
PURPLE, TEAL = '#CCB1F8', '#73DFCD'

def font(size, bold=False):
    return ImageFont.truetype('DejaVuSans-Bold.ttf' if bold else 'DejaVuSans.ttf', size)

FONTS = {(s,b):font(s,b) for s,b in ((17,False),(19,False),(20,False),(20,True),(24,True),(29,True),(32,True))}

def frame(t):
    img=Image.new('RGB',(W,H),BG); d=ImageDraw.Draw(img)
    def say(x,y,s,size=20,color=TEXT,bold=False):
        d.text((x,y),s,font=FONTS[size,bold],fill=color,anchor='lt')
    say(28,20,'AI 101   /   DISTRIBUTED CLAIM VERIFICATION',17,TEAL)
    say(28,57,'A human and an AI act on one claim',32,bold=True)
    phase=0 if t<3 else 1 if t<6 else 2 if t<9 else 3
    top=['Before evidence arrives: deliver one qubit to each local reader.',
         'Private flags arrive. Each desk knows its own flag.',
         'Each flag sets a local axis. One possible readout is shown.',
         'Both commit. The scorer can now compare the outputs.']
    say(30,111,top[phase],20,MUTED)
    for i,(l,accent,worker,flag,angle,bit) in enumerate([(28,PURPLE,'Human analyst','1  /  warning','90°','0'),(490,TEAL,'AI service','0  /  no warning','−45°','1')]):
        d.rounded_rectangle((l,159,l+442,410),radius=15,fill=PANEL)
        # Actor symbols distinguish an operator from a software executor.
        if i==0:
            d.ellipse((l+20,178,l+45,203),outline=accent,width=3)
            d.arc((l+9,204,l+56,244),184,356,fill=accent,width=4)
        else:
            d.rounded_rectangle((l+17,179,l+50,212),6,outline=accent,width=3)
            for k in (22,30,38,46):
                d.line((l+k,172,l+k,178),fill=accent,width=2);d.line((l+k,213,l+k,219),fill=accent,width=2)
            d.ellipse((l+30,192,l+37,199),fill=accent)
        say(l+70,182,'Desk '+('A' if i==0 else 'B')+'  /  '+worker,24,accent,True)
        d.line((l+18,230,l+424,230),fill='#486078',width=2)
        say(l+20,249,'Local reader',19,MUTED);say(l+188,249,'One qubit ready',20,bold=True)
        for yy,label,value,show in [(290,'Private flag',flag,phase>=1),(331,'Local axis',angle,phase>=2),(371,'Committed bit',bit,phase>=3)]:
            say(l+20,yy,label,19,MUTED);say(l+188,yy,value if show else '…',20,accent if show else MUTED,True)
    foot=['The two desks share the pair before the new flags exist.',
          'On this round, no new flag crosses before the deadline.',
          'Either local reading is 0 or 1 with equal probability.',
          'A warning requires different bits. Outputs 0 and 1 earn the team reward.']
    say(30,434,foot[phase],20,TEAL,False)
    for k in range(4):
        xx=30+228*k;d.rounded_rectangle((xx,488,xx+205,495),3,fill=[PURPLE,TEAL][k%2] if k<=phase else '#415264')
    say(31,506,'Prepare pair                      Observe locally                 Measure locally                 Score after both act',17,MUTED)
    return img

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('video',type=Path);p.add_argument('--gif',type=Path);p.add_argument('--poster',type=Path);a=p.parse_args()
    if a.poster: frame(13).save(a.poster)
    if a.gif:
        f=[frame(t).resize((768,432),Image.Resampling.LANCZOS) for t in (0,3,6,9)]
        f[0].save(a.gif,save_all=True,append_images=f[1:],duration=[3000,3000,3000,6000],loop=0,disposal=2,optimize=True)
    cmd=['ffmpeg','-hide_banner','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-an','-c:v','libx264','-preset','veryfast','-crf','19','-pix_fmt','yuv420p','-movflags','+faststart',str(a.video)]
    with subprocess.Popen(cmd,stdin=subprocess.PIPE) as proc:
        for t,seconds in [(0,3),(3,3),(6,3),(9,6)]:
            pixels=frame(t).tobytes()
            for _ in range(FPS*seconds):proc.stdin.write(pixels)
        proc.stdin.close()
        if proc.wait():raise SystemExit('FFmpeg failed')

if __name__=='__main__':main()
