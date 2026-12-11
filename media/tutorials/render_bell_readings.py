"""Render the two introductory Bell-pair films using the Quantum 101 PennyLane circuit."""
import argparse
import math
from pathlib import Path
import subprocess

import numpy as np
import pennylane as qml
from PIL import Image, ImageDraw, ImageFont

BG, INK, TEAL, PLUM, RUST = "#FAF7FA", "#30243B", "#00685C", "#684A79", "#945337"
FPS, SECONDS = 15, 11

@qml.qnode(qml.device("default.qubit", wires=2))
def probabilities(left_angle, right_angle):
    qml.Hadamard(0)
    qml.CNOT(wires=[0, 1])
    qml.RY(-left_angle, 0)
    qml.RY(-right_angle, 1)
    return qml.probs(wires=[0, 1])

def label(canvas, position, message, size, color=INK, bold=False, anchor="lm"):
    folder = Path("/usr/share/fonts/truetype/artifacts/dm-sans")
    name = "DMSans_700Bold.ttf" if bold else "DMSans_400Regular.ttf"
    fallback = "DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf"
    face = ImageFont.truetype(str(folder / name) if (folder / name).exists() else fallback, size)
    canvas.text(position, message, font=face, fill=color, anchor=anchor)

def frame(name, seconds, match_probability, winning_probability):
    image = Image.new("RGB", (960,540), BG)
    d = ImageDraw.Draw(image)
    if name == "bell":
        label(d,(42,47),"ONE FRESH PAIR  ·  SAME MEASUREMENT SETTING",27,PLUM,True)
        reading = (0,1,1,0,1,0)[min(5,int(seconds/1.85))]
        for left, desk in ((44,"Left desk"),(504,"Right desk")):
            d.rounded_rectangle((left,127,left+409,383),22,fill=("#DDEFE8" if left==44 else "#EBE2F0"))
            label(d,(left+204,170),desk,32,INK,True,"mm")
            label(d,(left+204,282),str(reading),112,TEAL if left==44 else PLUM,True,"mm")
        label(d,(480,431),"Example readings from distinct pairs",29,INK,False,"mm")
        label(d,(480,485),f"Both 0: {match_probability*100:.0f}%     ·     Both 1: {match_probability*100:.0f}%",34,TEAL,True,"mm")
    else:
        label(d,(49,45),"100 REPEATS OF ONE WARNING CASE",32,PLUM,True)
        total = round(winning_probability * 100)
        revealed = min(100, max(0, round(seconds*20)))
        for i in range(100):
            row,col=divmod(i,10);cx,cy=66+39*col,108+39*row
            # Rounded theoretical counts, deliberately grouped for reading.
            correct = i < total
            if i>=revealed: d.ellipse((cx-13,cy-13,cx+13,cy+13),outline="#D8D2DA",width=2)
            elif correct: d.ellipse((cx-13,cy-13,cx+13,cy+13),fill=TEAL)
            else:
                d.rectangle((cx-12,cy-12,cx+12,cy+12),outline=RUST,width=3)
                d.line((cx-7,cy,cx+7,cy),fill=RUST,width=3)
        label(d,(490,188),f"About {total} correct",49,TEAL,True)
        label(d,(491,241),"Different readings",32)
        label(d,(490,336),f"About {100-total} missed",48,RUST,True)
        label(d,(491,390),"Matching readings",32)
        label(d,(48,508),"Rounded expected counts. An actual run of 100 will vary.",26,INK)
    return image

def main(folder):
    folder.mkdir(exist_ok=True,parents=True)
    same=np.asarray(probabilities(0,0));case=np.asarray(probabilities(math.pi/2,-math.pi/4))
    np.testing.assert_allclose(same,[.5,0,0,.5],atol=1e-12)
    win=float(case[1]+case[2])
    for name in ("bell","measurement"):
        path=folder/(name+".mp4")
        cmd=["ffmpeg","-v","error","-y","-f","rawvideo","-s","960x540","-pix_fmt","rgb24","-r",str(FPS),"-i","-","-c:v","libx264","-threads","2","-crf","17","-preset","veryfast","-pix_fmt","yuv420p",str(path)]
        with subprocess.Popen(cmd,stdin=subprocess.PIPE) as proc:
            for i in range(SECONDS*FPS):
                image=frame(name,i/FPS,float(same[0]),win)
                proc.stdin.write(image.tobytes())
                if i==86:image.save(folder/(name+"-poster.png"))
            proc.stdin.close()
            if proc.wait():raise RuntimeError("FFmpeg could not finish "+name)

if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output",type=Path)
    main(parser.parse_args().output)
