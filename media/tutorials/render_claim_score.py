from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import subprocess
import argparse
from functools import lru_cache

@lru_cache(maxsize=32)
def face(size, heavy):
    name = "DMSans_700Bold.ttf" if heavy else "DMSans_400Regular.ttf"
    system_face = Path("/usr/share/fonts/truetype/artifacts/dm-sans") / name
    fallback = "DejaVuSans-Bold.ttf" if heavy else "DejaVuSans.ttf"
    return ImageFont.truetype(str(system_face) if system_face.exists() else fallback, size)

def label(d, xy, s, z, c="#302439", heavy=False, anchor="lm"):
    d.text(xy,s,fill=c,font=face(z,heavy),anchor=anchor)
def frame(t):
 flag=t<6.2;chosen=(0,1) if t<3.2 else (1,1);y0=193
 im=Image.new('RGB',(960,540),'#F3EFEB');d=ImageDraw.Draw(im)
 label(d,(32,37),'WORKED CASE     /     HIGH RISK, VALUE 2',23,'#68506C',True)
 label(d,(32,92),'A sees 1, B sees 0' if flag else 'A sees 0, B sees 0',43,heavy=True)
 d.rounded_rectangle((600,51,927,122),10,fill='#DCC4AE' if flag else '#C8E5D7');label(d,(765,88),'Warning' if flag else 'Both clear',39,'#3F3435' if flag else '#005A4C',True,'mm')
 for j in range(2):label(d,(385+320*j,161),'B outputs '+str(j),28,heavy=True,anchor='mm')
 for i in range(2):
  label(d,(27,y0+53+103*i),'A outputs '+str(i),28,heavy=True)
  for j in range(2):
   correct=bool(i^j)==flag;chosen_here=(i,j)==chosen
   x0=228+j*320;y=y0+103*i
   d.rounded_rectangle((x0,y,x0+308,y+91),10,fill='#D2EBDF' if correct else '#F4DDD3',outline='#2E233A' if chosen_here else None,width=6)
   label(d,(x0+154,y+47),'+2.00' if correct else '−2.10',48,'#075C4D' if correct else '#854632',True,'mm')
 words=('01 reports a warning. Correct.' if t<3.2 else '11 reports no warning. Incorrect.') if flag else '11 reports no warning. Correct.'
 d.rounded_rectangle((24,423,936,516),11,fill='#33283F')
 label(d,(480,469),words,37,'white',True,'mm')
 return im
if __name__ == "__main__":
    parser=argparse.ArgumentParser(description="Animate the two-bit ClaimVerify score matrix with Pillow and FFmpeg.")
    parser.add_argument("output",type=Path)
    R=parser.parse_args().output
    R.mkdir(exist_ok=True,parents=True)
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-s','960x540','-pix_fmt','rgb24','-r','15','-i','-','-c:v','libx264','-threads','2','-crf','17','-preset','veryfast','-pix_fmt','yuv420p',str(R/'claim-round.mp4')],stdin=subprocess.PIPE)
    for i in range(150):
     im=frame(i/15);p.stdin.write(im.tobytes())
     if i==12:im.save(R/'claim-round-poster.png')
    p.stdin.close();assert p.wait()==0
