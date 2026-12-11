"""Animate ClaimVerify as a comparison of the required and reported answers."""
import argparse
from functools import lru_cache
from pathlib import Path
import subprocess

from PIL import Image, ImageDraw, ImageFont

@lru_cache(maxsize=32)
def face(size, bold):
    name = "DMSans_700Bold.ttf" if bold else "DMSans_400Regular.ttf"
    path = Path("/usr/share/fonts/truetype/artifacts/dm-sans") / name
    fallback = "DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf"
    return ImageFont.truetype(str(path) if path.exists() else fallback, size)

def label(draw, point, text, size, color="#302439", bold=False, anchor="mm"):
    draw.text(point, text, fill=color, font=face(size,bold), anchor=anchor)

def frame(seconds):
    if seconds < 3.3:
        flags, buttons = (0,0), (1,1)
        example = "Neither record warns. Two matching buttons report no warning."
    elif seconds < 6.6:
        flags, buttons = (1,1), (1,1)
        example = "Both records warn. The same buttons miss the warning."
    else:
        flags, buttons = (1,1), (0,1)
        example = "Both records warn. Different buttons correctly report a warning."
    required = int(any(flags))
    reported = int(buttons[0] != buttons[1])
    im=Image.new("RGB",(960,540),"#F8F5F8")
    d=ImageDraw.Draw(im)
    label(d,(600,43),"TEAM REPORTS",32,"#65447E",True)
    label(d,(95,101),"Records show",28,"#433448",True,"lm")
    for col,name in enumerate(("No warning","Warning")):
        label(d,(426+323*col,104),name,35,bold=True)
    for row,name in enumerate(("No warning","Warning")):
        label(d,(35,205+135*row),name,33,bold=True,anchor="lm")
        for col in range(2):
            ok=row==col
            x,y=269+323*col,146+135*row
            active=(row,col)==(required,reported)
            d.rounded_rectangle((x,y,x+305,y+117),13,fill="#D6ECE1" if ok else "#F1DED5",
                                outline="#3B2A42" if active else None,width=6)
            name="Correct" if ok else ("False warning" if row==0 else "Missed warning")
            label(d,(x+152,y+58),name,37 if ok else 29,"#006553" if ok else "#86482F",True)
    d.rounded_rectangle((19,436,940,524),12,fill="#33283F")
    label(d,(480,480),example,26,"white",True)
    return im

if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output",type=Path)
    folder=parser.parse_args().output
    folder.mkdir(exist_ok=True,parents=True)
    args=["ffmpeg","-v","error","-y","-f","rawvideo","-s","960x540","-pix_fmt","rgb24","-r","15","-i","-","-c:v","libx264","-threads","2","-crf","17","-preset","veryfast","-pix_fmt","yuv420p",str(folder/"claim-round.mp4")]
    with subprocess.Popen(args,stdin=subprocess.PIPE) as proc:
        for i in range(150):
            image=frame(i/15)
            proc.stdin.write(image.tobytes())
            if i==12:image.save(folder/"claim-round-poster.png")
        proc.stdin.close()
        if proc.wait():raise RuntimeError("FFmpeg could not finish the score animation")
