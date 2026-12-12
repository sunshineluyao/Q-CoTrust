"""One-step rendezvous. Teaching extension of Zhang's Q-CoTrust notebooks.
Tucker et al. (2024), doi:10.1088/1367-2630/ad78f8. Run from this directory.
The scheduler visits states for evaluation. Each local agent acts only on its own start and its own readout.
"""
import os
os.environ.setdefault('MUJOCO_GL','egl')
import itertools as it, math, csv, json
from pathlib import Path
import numpy as np
import mesa, pennylane as qml, nashpy as nash
from functools import lru_cache
rooms=(1,2,3)
starts=list(it.product(rooms,repeat=2))
policies=list(it.product([0,1],repeat=3))
exits={r:tuple(v for v in rooms if v!=r) for r in rooms}
# Each robot encodes a move as the lower (0) or higher (1) numbered neighbour.
class Robot(mesa.Agent):
    def plan(self,rule):
        return exits[self.start][rule[self.start-1]]
    def arrive(self,bit):
        self.end=exits[self.start][bit]
        return self.end
class Meeting(mesa.Model):
    def __init__(self):
        super().__init__(rng=7)
        self.a,self.b=Robot(self),Robot(self)
        self.log=[]
    def play(self,x,y,policyA=None,policyB=None,readings=None):
        self.a.start,self.b.start=x,y
        if readings is None:
            u=self.a.plan(policyA);v=self.b.plan(policyB)
        else:
            u=self.a.arrive(readings[0]);v=self.b.arrive(readings[1])
        self.log.append((x,y,u,v,int(u==v)))
        return int(u==v)
model=Meeting()
M=np.array([[sum(model.play(x,y,a,b) for x,y in starts) for b in policies] for a in policies])
assert M.max()==5
game=nash.Game(M/9,M/9)
from quantecon.game_theory import NormalFormGame
G = NormalFormGame(np.stack((M, M), axis=-1) / 9)
assert G.is_nash((0, 0))
print("QuantEcon and Nashpy check the same complete local strategies.")
assert all(game.is_best_response(np.eye(8)[0],np.eye(8)[0]))
np.savetxt('all-64-plans.csv',M,fmt='%i',delimiter=',',header=','.join(''.join(map(str,k)) for k in policies),comments='')
def csvout(name,head,rows):
    with open(name,'w',newline='') as f:
        writer=csv.writer(f);writer.writerow(head);writer.writerows(rows)
csvout('mesa-trace.csv',['start_A','start_B','end_A','end_B','meet'],model.log[:9])
print('Mesa: 64 plan pairs, 9 starts each. Best number of meetings:',M.max())
print('Both choose the lower label:',model.log[:9])
# Bell circuit from the Q-CoTrust Quantum 101 notebook, with graph-based angles.
@qml.qnode(qml.device("default.qubit",wires=2))
def circuit(alice,bob):
    qml.Hadamard(wires=0)
    qml.CNOT(wires=[0,1])
    qml.RY(-alice,wires=0)
    qml.RY(-bob,wires=1)
    return qml.probs(wires=[0,1])
def angle(r):return math.radians((r-1)*60)
qlog=[];values=[]
for x,y in starts:
    probs=np.asarray(circuit(angle(x),angle(y)),float)
    assert np.isclose(probs.sum(),1)
    p=0
    for bits,pr in zip(it.product([0,1],repeat=2),probs):
        win=model.play(x,y,readings=bits)
        qlog.append((x,y,*bits,*model.log[-1][2:],float(pr)))
        p+=win*pr
    values.append(p)
assert np.allclose(values,[1,.375,.375,.375,1,.375,.375,.375,1])
assert np.isclose(np.mean(values),7/12)
print('PennyLane: rooms 1,2:',circuit(0,math.pi/3),'mean over all starts:',np.mean(values))
csvout('bell-actions.csv',['start_A','start_B','bit_A','bit_B','end_A','end_B','meet','conditional_probability'],qlog)
record=next(t for t in qlog if t[:4]==(1,2,1,1))
print('Selected one successful branch for replay, not an estimated win rate:',record)
def gate(v):
    gross=4.1*(1/3+v/4-5/9)
    return (v,gross,gross-.085,'pair' if gross>.085 else 'classical')
print('Pilot expected scores at fixed visibility:',gate(.96),gate(1.0))
csvout('adoption.csv',['visibility','gross_increment','increment_after_0.085','route'],[gate(v) for v in (.90,.96,.98,1)])
if os.environ.get('SKIP_RENDER'): raise SystemExit
# Kinematic replay. Feet alternately plant and swing on a level surface.
# MuJoCo forward kinematics renders the pose, not learned balance or locomotion.
import mujoco as mj
from PIL import Image
import subprocess
stations={1:(-1.44,.95),2:(1.44,.95),3:(0,-.96)}
xml=['''<mujoco><compiler angle="radian"/><visual><global offwidth="1056" offheight="640"/><quality offsamples="4"/><headlight ambient=".38 .37 .42" diffuse=".55 .54 .55" specular=".3 .3 .3"/></visual>
<default><geom contype="0" conaffinity="0"/></default><worldbody>
<camera name="main" pos="0 -5.6 4.12" xyaxes="1 0 0 0 .535 .845" fovy="35"/>
<light pos="-2 -3 6" dir=".27 .4 -1" type="directional" diffuse=".75 .77 .89"/>
<light pos="3 3 4" dir="-.5 -.6 -.6" type="directional" diffuse=".55 .4 .8" castshadow="false"/>
<geom type="plane" size="9 9 .1" rgba=".115 .078 .18 1"/>''']
def geom(kind,pos,size,col):
    xml.append(f'<geom type="{kind}" pos="{pos}" size="{size}" rgba="{col} 1"/>')
for a,b in [(1,2),(2,3),(3,1)]:
    x,y=stations[a];u,v=stations[b]
    xml.append(f'<geom type="capsule" fromto="{x} {y} .008 {u} {v} .008" size=".025" rgba=".55 .48 .7 1"/>')
for i,(x,y) in stations.items():
    for radius,z,color in [(.73,.012,'.58 .47 .77'),(.685,.018,'.225 .165 .34')]:
        geom('cylinder',f'{x} {y} {z}',f'{radius} .003',color)
    for j in range(i):
        geom('cylinder',f'{x+.15*(j-(i-1)/2)} {y-.51} .029','.05 .006','.9 .87 .98')
dark='.058 .077 .135';white='.86 .89 .96';silver='.24 .27 .36'
def joint(n,p,axis='1 0 0'):
    xml.append(f'<body name="{n}" pos="{p}"><joint name="{n}" type="hinge" axis="{axis}"/>')
for name,col in [('A','.02 .85 .70'),('B','.90 .38 1')]:
    xml.append(f'<body name="{name}"><freejoint name="{name}"/>')
    geom('ellipsoid','0 0 0','.166 .099 .086',dark)
    geom('cylinder','0 0 .105','.112 .09',silver)
    geom('ellipsoid','0 0 .238','.215 .136 .184',white)
    geom('box','0 -.132 .275','.077 .01 .026',dark)
    geom('box','0 -.147 .275','.048 .005 .011',col)
    geom('cylinder','0 0 .41','.075 .073',dark)
    joint(name+'neck','0 0 .445','0 0 1')
    geom('ellipsoid','0 0 .135','.189 .157 .17',white)
    geom('ellipsoid','0 -.092 .14','.188 .105 .118',dark)
    for s in [-1,1]:
        geom('ellipsoid',f'{s*.067} -.191 .15','.021 .016 .036',col)
        geom('ellipsoid',f'{s*.181} 0 .124','.037 .079 .086',col)
    xml.append('</body>')
    for s in [-1,1]:
        key=name+str(s)
        joint(key+'arm',f'{s*.242} 0 .32')
        geom('sphere','0 0 0','.079',col);geom('capsule','0 0 -.106','.061 .064',white)
        joint(key+'elbow','0 0 -.24')
        geom('sphere','0 0 0','.057',dark);geom('capsule','0 0 -.119','.063 .068',white)
        geom('ellipsoid','0 0 -.25','.052 .064 .082',dark)
        xml.append('</body></body>')
        joint(key+'hip',f'{s*.108} 0 0')
        geom('capsule','0 0 -.161','.078 .092',white)
        joint(key+'knee','0 0 -.338')
        geom('sphere','0 0 0','.08',dark);geom('capsule','0 0 -.17','.068 .081',white)
        geom('cylinder','0 0 -.215','.072 .015',col)
        joint(key+'ankle','0 0 -.338')
        geom('box','0 -.029 -.037','.08 .135 .04',dark)
        geom('box','0 -.057 -.008','.074 .103 .037',white)
        xml.append('</body></body></body>')
    xml.append('</body>')
xml.append('</worldbody></mujoco>')
Path('scene.xml').write_text(''.join(xml))
scene=mj.MjModel.from_xml_string(''.join(xml));d=mj.MjData(scene)
def clip01(t):return min(1.,max(0.,t))
def smooth(t):
    t=clip01(t);return t*t*(3-2*t)
def setj(n,x):d.joint(n).qpos[0]=x
def pose(name,begin,end,side,t):
    x,y=stations[begin];u,v=stations[end];u+=side*.388
    yaw=math.atan2(u-x,y-v);length=math.hypot(u-x,v-y)
    n=8;step=length/n;phase=max(0.,min(n,t))
    swing=math.sin(math.pi*phase);sw=math.sin(math.pi*phase/8)**.3
    dist=phase*step
    pelvis=.625-.019*math.cos(2*math.pi*phase)
    f=d.joint(name).qpos
    f[:3]=[x+(u-x)*phase/n+.026*swing*math.cos(yaw),y+(v-y)*phase/n+.026*swing*math.sin(yaw),.101+pelvis]
    f[3:]=[math.cos(yaw/2),0,0,math.sin(yaw/2)]
    setj(name+'neck',-yaw*.65*(1-smooth(t+.4))-side*.46*smooth(t-7.9))
    for sideleg in [-1,1]:
        key=name+str(sideleg)
        parity=0 if sideleg<0 else 1
        foot=0;lift=0
        for j in range(parity,n,2):
            start=max(0,j-1)*step;target=min(n,j+1)*step
            if phase<j:break
            r=clip01(phase-j)
            foot=start+(target-start)*smooth(r);lift=.101*math.sin(math.pi*r)**2
        # The trailing foot completes its last half-stride into the standing pose.
        if parity==0 and phase>7:foot=7*step+smooth(phase-7)*step;lift=.058*math.sin(math.pi*(phase-7))**2
        rise=pelvis-lift;reach=foot-dist
        half=math.acos(min(1.,math.hypot(reach,rise)/.676))
        hip=-math.atan2(reach,rise)-half
        for suffix,angle in [('hip',hip),('knee',2*half),('ankle',-hip-2*half),('arm',sideleg*.42*math.cos(math.pi*phase)*sw+.09),('elbow',-.41+.075*swing*sideleg)]:setj(key+suffix,angle)
video=subprocess.Popen(['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1056x640','-r','24','-i','-','-vcodec','libx264','-preset','veryfast','-threads','3','-crf','15','-pix_fmt','yuv420p','-movflags','+faststart','replay.mp4'],stdin=subprocess.PIPE)
rows=[]
with mj.Renderer(scene,height=640,width=1056) as r:
    for frame in range(144):
        t=(frame-20)/12
        pose('A',record[0],record[4],-1,t);pose('B',record[1],record[5],1,t)
        mj.mj_forward(scene,d);r.update_scene(d,camera='main');pixels=r.render()
        if frame in [0,45,65,84,143]:Image.fromarray(pixels).save(f'humanoid{frame}.png')
        rows.append([frame,frame/24,*d.qpos])
        video.stdin.write(pixels.tobytes())
video.stdin.close();assert video.wait()==0
csvout('replay-trace.csv',['frame','time']+[f'qpos{i}' for i in range(scene.nq)],rows)
print('Final locations:',d.body('A').xpos,d.body('B').xpos)
