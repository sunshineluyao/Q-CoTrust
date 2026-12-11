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
def frame(seconds):
    # Compare reporting the raw flags with another action pair on the same facts.
    # In the middle segment an alternative output pair can encode a warning.
    if seconds < 3.2:
        x, y, a, b = 1, 1, 1, 1
        report = "Same buttons → no warning. Miss."
    elif seconds < 6.2:
        x, y, a, b = 1, 1, 0, 1
        report = "Different buttons → warning. Correct."
    else:
        x, y, a, b = 0, 0, 1, 1
        report = "Same buttons → no warning. Correct."
    target = x | y
    im = Image.new("RGB", (960,540), "#F3EFEB")
    draw = ImageDraw.Draw(im)
    label(draw,(32,37),"FIXED XOR   /   EXAMPLE TEAM POINTS",23,"#68506C",True)
    label(draw,(32,92),"Both records warn" if target else "Neither record warns",42,heavy=True)
    tag = "Warning" if target else "No warning"
    draw.rounded_rectangle((590,51,927,122),10,fill="#DCC4AE" if target else "#C8E5D7")
    label(draw,(759,88),tag,38,"#3F3435" if target else "#005A4C",True,"mm")
    for col in range(2):
        label(draw,(385+320*col,161),f"AI sends {col}",28,heavy=True,anchor="mm")
    for row in range(2):
        label(draw,(15,246+103*row),f"Human sends {row}",28,heavy=True)
        for col in range(2):
            correct = (row ^ col) == target
            selected = (row,col) == (a,b)
            left, top = 228+320*col, 193+103*row
            draw.rounded_rectangle((left,top,left+308,top+91),10,
                fill="#D2EBDF" if correct else "#F4DDD3",outline="#2E233A" if selected else None,width=6)
            label(draw,(left+154,top+47),"+2.00" if correct else "−2.10",48,
                "#075C4D" if correct else "#854632",True,"mm")
    draw.rounded_rectangle((24,423,936,516),11,fill="#33283F")
    label(draw,(480,469),report,33,"white",True,"mm")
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
