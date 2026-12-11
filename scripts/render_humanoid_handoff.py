"""Render the two silent SaTQuML teaching scenes with the Unitree G1 MuJoCo model.

Usage: python scripts/render_humanoid_handoff.py /path/to/unitree_g1 output_dir
The model folder contains g1.xml and assets/ from MuJoCo Menagerie. See the film
credits in media/tutorials/README.md. Install mujoco, numpy and Pillow, and put
ffmpeg on PATH. The arm is a scripted kinematic replay of a local action.
"""
import argparse
import os
from pathlib import Path
import subprocess
os.environ.setdefault("MUJOCO_GL", "egl")
import mujoco
import numpy as np
from PIL import Image, ImageDraw, ImageFont

W, H, FPS = 1200, 440, 15
FONT = Path("/usr/share/fonts/truetype/artifacts/dm-sans")
INK, TEAL, PLUM = "#262234", "#086457", "#624B79"
MINT, LILAC, PAPER = "#E8F4EE", "#F0EBF6", "#FFFBF4"
SKIN, SHADOW = "#C57E57", "#93573D"

def font(size, bold=False):
    for name in [FONT / ("DMSans_700Bold.ttf" if bold else "DMSans_400Regular.ttf"),
                 "DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf"]:
        try:
            return ImageFont.truetype(str(name), size)
        except OSError:
            continue
    raise RuntimeError("Install DM Sans or DejaVu Sans")

def label(draw, pos, value, size, color, bold=False):
    draw.text(pos, value, fill=color, font=font(size,bold), anchor="lm")

def silhouette(im, color, commands):
    vertices=[]
    for operation, coords in commands:
        if operation in ("moveto", "lineto"):
            vertices.append(coords)
        elif operation=="curveto":
            p0=np.array(vertices[-1]);p1,p2,p3=np.array(coords).reshape(3,2)
            for u in np.linspace(0,1,16)[1:]:
                v=1-u
                point=v**3*p0+3*v**2*u*p1+3*v*u**2*p2+u**3*p3
                vertices.append(tuple(point))
    ImageDraw.Draw(im).polygon(vertices,fill=color)

def human(im, phase):
    draw=ImageDraw.Draw(im)
    # Profile of the analyst, facing the local terminal.
    draw.ellipse((111,112,166,176),fill="#362C31")
    silhouette(im,SKIN,[("moveto",(149,135)),("curveto",(168,104,210,111,225,139)),
        ("curveto",(228,150,225,162,236,172)),("lineto",(226,176)),
        ("curveto",(227,193,213,206,194,204)),("lineto",(194,225)),
        ("lineto",(159,225)),("lineto",(170,187)),("curveto",(141,180,139,152,149,135)),("close",())])
    silhouette(im,"#342831",[("moveto",(145,161)),("curveto",(128,123,155,100,184,105)),
        ("curveto",(215,103,227,118,229,140)),("curveto",(211,142,201,133,194,128)),
        ("curveto",(192,145,176,154,168,158)),("lineto",(165,177)),("lineto",(150,179)),("close",())])
    draw.ellipse((162,154,178,171),fill=SKIN)
    draw.ellipse((217,153,222,158),fill="#342831")
    draw.line((216,186,225,184),fill=SHADOW,width=2)
    draw.ellipse((163,169,170,176),fill="#D9AF63")
    silhouette(im,"#166B61",[("moveto",(158,209)),("curveto",(120,209,111,234,108,276)),
        ("lineto",(105,337)),("lineto",(210,337)),("lineto",(215,270)),
        ("curveto",(215,240,201,220,192,209)),("curveto",(179,222,167,220,158,209)),("close",())])
    draw.polygon([(158,209),(184,226),(172,242),(150,218)],fill="#79BCA8")
    # Bend the elbow, then extend the hand to the local input pad.
    elbow=(211+int(14*phase),291-int(11*phase))
    hand=(262+int(69*phase),291-int(36*phase))
    draw.line([(184,236),elbow],fill="#09594F",width=31)
    draw.ellipse((elbow[0]-15,elbow[1]-15,elbow[0]+15,elbow[1]+15),fill="#09594F")
    draw.line([elbow,hand],fill=SKIN,width=15)
    draw.ellipse((hand[0]-9,hand[1]-8,hand[0]+13,hand[1]+6),fill=SKIN)
    draw.line([hand,(hand[0]+15,hand[1]-8)],fill=SKIN,width=5)
    draw.line((68,340,500,340),fill="#B1C9BD",width=3)

def display(im, x, color, record, submitted):
    d=ImageDraw.Draw(im)
    d.rounded_rectangle((x,158,x+200,277),12, fill="#FFFFFF",outline=color,width=3)
    d.rectangle((x+87,278,x+110,299),fill=color)
    d.rounded_rectangle((x+58,297,x+139,305),5,fill=color)
    label(d,(x+13,181),record[0],17,color,True)
    label(d,(x+13,214),record[1],24,INK,True)
    if submitted:
        d.rounded_rectangle((x+13,239,x+185,264),7,fill=color)
        label(d,(x+21,251),submitted,16,"#FFFFFF",True)
    else:
        d.line((x+14,250,x+127,250),fill="#BDBBC2",width=3)

class Robot:
    def __init__(self, path):
        self.model=mujoco.MjModel.from_xml_path(str(path/"g1.xml"))
        self.data=mujoco.MjData(self.model)
        self.model.vis.headlight.ambient[:]=(.52,.52,.52)
        self.model.vis.headlight.diffuse[:]=(.8,.8,.8)
        self.renderer=mujoco.Renderer(self.model,height=300,width=302)
        self.option=mujoco.MjvOption()
        self.option.geomgroup[3]=0
        self.cam=mujoco.MjvCamera()
        self.cam.lookat[:]=(0,0,.98)
        self.cam.distance=1.28
        self.cam.elevation=-6
        self.cam.azimuth=140
        self.cache={}
    def pose(self, phase):
        # A finite set of poses is enough for the slow register-and-return motion.
        frame=round(phase*45)
        if frame not in self.cache:
            t=frame/45
            mujoco.mj_resetDataKeyframe(self.model,self.data,0)
            for joint,angle in {"right_shoulder_pitch_joint":.15-.90*t,
                                "right_elbow_joint":1.28-.68*t,
                                "right_shoulder_roll_joint":-.22-.15*t,
                                "right_wrist_roll_joint":.22*t,
                                "waist_yaw_joint":-.10*t}.items():
                self.data.qpos[self.model.joint(joint).qposadr[0]]=angle
            mujoco.mj_forward(self.model,self.data)
            self.renderer.update_scene(self.data,self.cam,scene_option=self.option)
            rgb=self.renderer.render().copy()
            self.renderer.enable_segmentation_rendering()
            visible=self.renderer.render()[:,:,0]>=0
            self.renderer.disable_segmentation_rendering()
            im=Image.fromarray(rgb)
            im.putalpha(Image.fromarray((visible*255).astype("uint8")))
            self.cache[frame]=im
        return self.cache[frame]

def smooth(t):
    t=min(1.,max(0.,t))
    return t*t*(3-2*t)

def scene(robot, seconds, case, still=False):
    # The final frame of slide 5 and opening frame of slide 6 match exactly.
    bridge = (case and seconds<.65) or (not case and seconds>=6.8)
    motion=smooth((seconds-1.25)/1.9)*(1-smooth((seconds-4.9)/1.6))
    if bridge: motion=0
    im=Image.new("RGB",(W,H),"#FCFAFC");d=ImageDraw.Draw(im)
    d.rounded_rectangle((1,1,592,363),18,fill=MINT)
    d.rounded_rectangle((607,1,1198,363),18,fill=LILAC)
    d.line((598,28,598,346),fill="#B8AFBE",width=2)
    concrete=case and not bridge
    for x,col,head,extra in [(26,TEAL,"A  /  HUMAN","Merchant analyst" if concrete else "Local decision maker"),
                              (632,PLUM,"B  /  AI","Payment platform" if concrete else "Humanoid executor")]:
        label(d,(x,30),head,22,col,True);label(d,(x,69),extra,30,INK,True)
    human(im,motion)
    rendered=robot.pose(motion).crop((0,0,302,286));im.paste(rendered,(710,77),rendered)
    d=ImageDraw.Draw(im);d.line((662,340,1122,340),fill="#C2B8CF",width=3)
    committed=seconds>=3.3 and not bridge
    left=("RECEIPT","1   Warning") if concrete else ("LOCAL RECORD","x")
    right=("LEDGER","0   No warning") if concrete else ("LOCAL RECORD","y")
    display(im,350,TEAL,left,("Send warning" if concrete else "Submitted   a") if committed else "")
    display(im,940,PLUM,right,("Local record" if concrete else "Submitted   b") if committed else "")
    if concrete and committed:
        # A timely classical bit reaches B. The larger source records stay local.
        d=ImageDraw.Draw(im)
        d.line((550,125,920,125),fill=TEAL,width=4)
        d.polygon([(920,118),(936,125),(920,132)],fill=TEAL)
        d.rounded_rectangle((567,108,713,141),8,fill="#FFFFFF",outline=TEAL,width=2)
        label(d,(579,124),"warning = 1",17,TEAL,True)
    if bridge:line="Two desks. Two records. One shared outcome."
    elif concrete and seconds<3.3:line="The merchant sees its receipt. The platform sees its ledger."
    elif concrete and seconds<5.4:line="The receipt flag arrives at the authorized platform before the decision."
    elif concrete:line="The platform computes 1 OR 0 = 1. At least one record has a warning."
    elif seconds<3.3:line="Each site reads its own record. The other site’s record stays private."
    else:line="Before the deadline, both sites commit a local action."
    d=ImageDraw.Draw(im);d.rounded_rectangle((1,377,1198,438),12,fill="#30263C")
    label(d,(23,406),line,25,"#FFFFFF",True)
    return im

def render_files(model,out):
    out.mkdir(parents=True,exist_ok=True)
    robot=Robot(model)
    try:
        for name,case in [("humanoid-handoff",False),("opening",True)]:
            parts=["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r",str(FPS),"-i","-","-an","-c:v","libx264","-threads","2","-preset","veryfast","-crf","18","-pix_fmt","yuv420p","-movflags","+faststart",str(out/(name+".mp4"))]
            proc=subprocess.Popen(parts,stdin=subprocess.PIPE)
            for i in range(8*FPS):
                im=scene(robot,i/FPS,case)
                proc.stdin.write(im.tobytes())
                if i==56: im.save(out/(name+"-poster.png"))
                if i==0: im.save(out/(name+"-first.png"))
                if i==8*FPS-1: im.save(out/(name+"-last.png"))
            proc.stdin.close()
            if proc.wait(): raise RuntimeError("ffmpeg failed")
    finally:
        robot.renderer.close()
if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("model",type=Path);p.add_argument("output",type=Path)
    opt=p.parse_args();render_files(opt.model,opt.output)
