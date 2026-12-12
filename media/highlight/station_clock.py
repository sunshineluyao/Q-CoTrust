import bpy as b, math, sys, os
from mathutils import Vector
from math import sin,cos,pi
arg=sys.argv[-1]
b.ops.wm.read_factory_settings(use_empty=True)
sc=b.context.scene;sc.render.engine='CYCLES';sc.cycles.samples=4;sc.cycles.max_bounces=2;sc.cycles.use_denoising=False;sc.render.resolution_percentage=100;sc.render.resolution_x=660;sc.render.resolution_y=720;sc.render.image_settings.file_format='PNG';sc.render.fps=18;sc.render.threads_mode='FIXED';sc.render.threads=4
sc.world=b.data.worlds.new("World");sc.world.color=(.025,.036,.085)
sc.view_settings.view_transform='AgX'; sc.view_settings.look='AgX - Medium High Contrast'
def mat(n,c,met=0,rough=.3,glow=0):
 m=b.data.materials.new(n);m.use_nodes=True;p=m.node_tree.nodes.get('Principled BSDF');p.inputs['Base Color'].default_value=(*c,1);p.inputs['Metallic'].default_value=met;p.inputs['Roughness'].default_value=rough
 if glow:p.inputs['Emission Color'].default_value=(*c,1);p.inputs['Emission Strength'].default_value=glow
 return m
cer=mat('Porcelain',(.77,.85,1),.29,.22); edge=mat('Edges',(.24,.35,.47),.75,.22);ink=mat('Carbon',(.022,.035,.07),.53,.28);viz=mat('Glass',(.005,.013,.024),.55,.14);teal=mat('Teal',(.01,.85,.77),.3,.19,2);vio=mat('Violet',(.52,.19,1),.36,.2,2.4);blue=mat('Blue',(.08,.38,1),.35,.2,1.8);gold=mat('warm',(1,.43,.075),.45,.19,1.3);back=mat('Backdrop',(.016,.022,.07),.13,.53)
def base(o,m,parent=None):
 if m:o.data.materials.append(m)
 if parent:o.parent=parent
 return o
def group(p,parent=None):
 o=b.data.objects.new('joint',None);b.context.collection.objects.link(o);o.location=p;o.parent=parent;return o
def box(p,d,m,r=.08,parent=None):
 b.ops.mesh.primitive_cube_add(size=1,location=p);o=b.context.object;o.dimensions=d;b.ops.object.transform_apply(location=False,rotation=False,scale=True);be=o.modifiers.new('precision','BEVEL');be.width=r;be.segments=6;o.modifiers.new('finish','WEIGHTED_NORMAL');return base(o,m,parent)
def ball(p,d,m,parent=None):
 b.ops.mesh.primitive_uv_sphere_add(segments=36,ring_count=20,location=p);o=b.context.object;o.scale=d if type(d)==tuple else (d,)*3;b.ops.object.shade_smooth();return base(o,m,parent)
def cyl(p,r,h,m,parent=None,rot=(0,0,0)):
 b.ops.mesh.primitive_cylinder_add(vertices=48,radius=r,depth=h,location=p,rotation=rot);o=b.context.object;be=o.modifiers.new('round','BEVEL');be.width=min(.035,h/4);be.segments=3;o.modifiers.new('finish','WEIGHTED_NORMAL');return base(o,m,parent)
def ring(p,r,t,m,parent=None,rot=(0,0,0)):
 b.ops.mesh.primitive_torus_add(major_radius=r,minor_radius=t,major_segments=64,minor_segments=8,location=p,rotation=rot);o=b.context.object;b.ops.object.shade_smooth();return base(o,m,parent)
def light(p,energy,size,c,tar):
 b.ops.object.light_add(type='AREA',location=p);o=b.context.object;o.data.energy=energy;o.data.shape='DISK';o.data.size=size;o.data.color=c;o.rotation_euler=(Vector(tar)-o.location).to_track_quat('-Z','Y').to_euler()
def view(p,t,span):
 b.ops.object.camera_add(location=p);cam=b.context.object;cam.data.type='ORTHO';cam.data.ortho_scale=span;cam.rotation_euler=(Vector(t)-cam.location).to_track_quat('-Z','Y').to_euler();sc.camera=cam;return cam
def robot():
 bod=group((0,0,0))
 box((0,0,.89),(2.15,1.13,1.72),ink,.43,bod)
 box((0,-.17,1.16),(2.37,1.12,1.13),cer,.4,bod)
 for j in range(3):box((0,-.62,.65-j*.22),(1.54-j*.12,.21,.17),edge,.07,bod)
 for s in [-1,1]:
  ball((s*1.23,0,1.34),.425,ink,bod)
  ball((s*1.52,0,1.26),(.41,.6,.58),cer,bod)
  for rad,dx,mt in [(.315,1.86,edge),(.26,1.92,ink),(.2,1.96,cer),(.09,2.0,teal)]:cyl((s*dx,0,1.27),rad,.08,mt,bod,(0,pi/2,0))
  box((s*1.55,0,.38),(.61,.71,1.1),cer,.23,bod)
 for j,m in enumerate([edge,ink,edge,teal,ink,edge]):cyl((0,0,1.68+.086*j),.44 if j in (0,5) else .355,.08,m,bod)
 box((0,-.741,1.28),(.78,.04,.16),ink,.02,bod)
 for x in range(7):box((-.28+.093*x,-.769,1.28),(.052,.015,.069),teal if x<5 else edge,.005,bod)
 hd=group((0,0,2.07),bod)
 box((0,0,.81),(2.03,1.63,1.59),cer,.55,hd)
 box((0,-.41,.805),(2.05,1.09,1.05),ink,.415,hd)
 box((0,-.5,.81),(1.99,1.02,.939),viz,.4,hd)
 for s in (-1,1):
  for rad,dx,ma in [(.415,1,ink),(.35,1.078,edge),(.306,1.13,cer),(.215,1.18,ink),(.14,1.213,teal)]:cyl((s*dx,.07,.82),rad,.097,ma,hd,(0,pi/2,0))
  for j in range(3):box((s*(.6+j*.065),-.76,.317),(.033,.048,.145),edge,.012,hd)
  ball((s*.401,-1.013,.844),(.081,.028,.147),teal,hd)
  box((s*.4,-.967,1.074),(.29,.046,.026),teal,.013,hd)
 cyl((0,0,1.59),.188,.044,edge,hd);cyl((0,0,1.62),.135,.038,teal,hd)
 for j in range(4):box((-.14+.09*j,-.808,.178),(.04,.04,.07),ink,.015,hd)
 return bod,hd
def k(o,att,v,f):setattr(o,att,v);o.keyframe_insert(data_path=att,frame=f)
def orb(g,m):
 ball((0,0,0),.09,m,g)
 ring((0,0,0),.38,.014,m,g,(.77,0,0));ring((0,0,0),.38,.014,m,g,(-.84,.32,0));ring((0,0,0),.38,.011,edge,g,(0,.6,.7))

from pathlib import Path
sc.render.resolution_x=850;sc.render.resolution_y=646
sc.cycles.samples=4;sc.render.threads=7;sc.cycles.max_bounces=2;sc.cycles.use_denoising=False;sc.cycles.use_adaptive_sampling=True
sc.world.color=(.046,.022,.088)
for pos,en,size,c in [((-3.5,-6,7),610,5,(1,.8,.58)),((4,2,6),1100,3,(.64,.29,1)),((-4,2,5),780,3,(.12,.9,.95)),((4,-6,3),430,5,(.65,.73,1))]:light(pos,en,size,c,(0,0,1.9))
purple=mat('plum',(.066,.028,.106),.18,.5);skin=mat('clay',(.68,.27,.12),0,.45);hair=mat('hair',(.055,.016,.018),0,.4);shirt=mat('cardigan',(.007,.28,.26),.05,.44);rose=mat('lips',(.21,.024,.015));mist=mat('type',(.95,.83,1),.01,.6,1.1)

bronze=mat('burnished brass',(.76,.35,.08),.76,.24)
glow=mat('lit dial',(1,.68,.222),.11,.23,1.8)
opal=mat('prismatic glass',(.14,.10,.24),.67,.24)
deep=mat('midnight',(.028,.01,.07),.3,.4)
navy=mat('marble',(.015,.008,.043),.18,.3)
box((0,6.4,4),(36,.25,20),navy,0)
box((0,.3,-.42),(35,19,.44),deep,0)
for side in [-1,1]:
 for j in range(3):
  x=side*(2.94+2.37*j)
  box((x,5,2.2),(2.23,.25,4.4),opal,.14)
  cyl((x,5,4.35),1.1,.24,opal,None,(pi/2,0,0))
  ring((x,4.87,4.35),1.12,.063,bronze,None,(pi/2,0,0))
  for q in range(-3,4):
   h=4.35+(1.16-(q*.29)**2)**.5
   box((x+q*.29,4.805,h/2),(.026,.04,h),bronze,.01)
  for q in range(1,8):box((x,4.83,.6*q),(2.22,.05,.02),gold,.005)
  bx=side*(1.77+j*2.37)
  cyl((bx,4.7,2.67),.145,5.4,bronze)
  for z in [1.0,3.9,5.18]:cyl((bx,4.7,z),.207,.19,bronze)
 for j in range(8):
  x=side*(1.52+j*.53)
  z=5.24+(j%4)*.3
  cyl((x,3.6,6.5),.014,2*(6.5-z),bronze)
  ball((x,3.6,z),.067+(j%3)*.034,glow)
 for z in [.65,1.05,5.65,5.77]:box((side*4,4.6,z),(6,.09,.065),bronze,.016)
pivot=group((0,2.86,3.88))
def face(r,dep,y,m):
 return cyl((0,y,0),r,dep,m,pivot,(pi/2,0,0))
face(1.48,.39,0,bronze);face(1.40,.41,-.012,ink);face(1.255,.14,-.19,glow)
for radius,thick,m in [(1.452,.04,gold),(1.37,.056,bronze),(1.30,.035,gold),(1.209,.013,bronze),(.915,.008,bronze)]:
 ring((0,-.269,0),radius,thick,m,pivot,(pi/2,0,0))
for i in range(60):
 theta=i*pi/30;big=i%5==0
 r=1.065 if big else 1.138
 tick=box((r*sin(theta),-.279,r*cos(theta)),(.052 if big else .022,.033,.188 if big else .058),ink,.009,pivot);tick.rotation_euler[1]=theta
for length,theta,w in [(.81,-pi/3,.092),(1.03,pi/3,.063)]:
 hand=group((0,-.323,0),pivot);hand.rotation_euler[1]=theta
 box((0,0,length/2), (w,.043,length),ink,.022,hand)
sec=group((0,-.36,0),pivot)
box((0,0,.41),(.027,.033,1.31),bronze,.009,sec)
for f,v in [(1,2.48),(101,3.53)]:k(sec,'rotation_euler',(0,v,0),f)
face(.105,.13,-.401,bronze)
g=group((0,2.85,0))
for r,z,h in [(.84,.18,.35),(.51,.42,.21),(.24,1.46,2),(.45,2.45,.16),(.143,5.4,.25)]:cyl((0,0,z),r,h,bronze,g)
ball((0,2.85,5.66),.177,bronze)
# The three luminous orbital rings recall the three disciplines.
for j,(x,z,m) in enumerate([(-.59,3.76,teal),(.59,3.76,vio),(0,4.52,gold)]):
 a=group((x,2.85,z))
 ring((0,0,0),1.895,.022,m,a,(pi/2,0,0))
 for f in range(1,102,5):
  t=(f-1)*.062832
  k(a,'rotation_euler',(.18*sin(t+j),0,.14*cos(t+j)),f)
 sat=group((0,0,0),a)
 ball((0,0,1.895),.055,m,sat)
 for f in range(1,102,5):k(sat,'rotation_euler',(0,(f-1)*.042+j*2.094,0),f)
person=group((0,-.65,.13));person.scale=(.75,)*3
ball((0,0,.49),(1.34,.69,.79),shirt,person);box((0,0,.34),(2.09,1,.75),shirt,.26,person)
cyl((0,0,1.26),.334,.78,skin,person);ring((0,0,1.19),.41,.11,cer,person)
head=group((0,0,1.44),person)
ball((0,.03,.69),(.769,.71,.975),skin,head);ball((0,.2,.91),(.851,.769,.992),hair,head)
ball((-.46,.1,1.57),(.55,.55,.54),hair,head)
for j in range(10):
 a=j*.59;ball((.68*cos(a),.067+.57*sin(a),1.2+.084*sin(j*2)),(.338,.28,.35),hair,head)
for side in [-1,1]:
 ball((side*.735,.03,.48),(.137,.156,.208),skin,head);ring((side*.771,-.077,.29),.088,.024,gold,head,(pi/2,0,0))
 ball((side*.288,-.648,.64),(.049,.04,.074),viz,head)
 box((side*.3,-.578,.83),(.225,.053,.045),hair,.021,head)
 ring((side*.306,-.717,.634),.213,.021,ink,head,(pi/2,0,0))
 box((side*.532,-.365,.638),(.055,.72,.041),ink,.015,head).rotation_euler[2]=-side*.51
box((0,-.724,.65),(.186,.04,.034),ink,.015,head)
ball((0,-.661,.48),(.077,.097,.092),skin,head)
for j in range(-7,8):ball((j*.017,-.594,.241+.00076*j*j),.017,rose,head)

for f,rx,z in [(1,-.06,.45),(30,.08,.3),(59,.14,-.38),(85,.02,-.1),(101,.005,.02)]:
 k(head,'rotation_euler',(rx,0,z),f)
for j,sign in enumerate([-1,1]):
 body,hd=robot();body.scale=(.67,)*3;body.location=(2.34*sign,.18,.15);body.rotation_euler[2]=-sign*.54
 for f,rx,z in [(1,-.19,-.36),(33,.03,-.2),(60,.21,-.14),(77,.05,.02),(101,.08,.14)]:
  k(hd,'rotation_euler',(rx,0,z*sign),f)
 for ob in b.data.objects:
  if sign>0 and ob.parent in [body,hd] and ob.type=='MESH' and ob.data.materials and ob.data.materials[0]==teal:ob.data.materials[0]=vio
for x,y,c in [(-2.34,.18,teal),(2.34,.18,vio),(0,-.65,gold)]:
 cyl((x,y,-.05),1.19,.352,ink);ring((x,y,.117),1.15,.027,c)
for j,m in enumerate([teal,vio]):
 a=group((0,0,0))
 orb(a,m);a.scale=(.72,)*3
 for f in range(1,102,5):
  u=(f-1)/100;theta=u*2*pi
  k(a,'location',((1-2*j)*(2.35-1.12*sin(u*pi)),.26+.33*sin(theta),3.28+.36*sin(theta+j*pi)),f)
  k(a,'rotation_euler',(theta,.36*theta,theta*.8),f)
cam=view((0,-14,4.85),(0,0,2.91),8.89)
for f,xx,sp,zz in [(1,-1.85,7.15,3.38),(38,-.84,8.48,3.03),(80,.01,8.95,2.9),(101,.20,8.90,2.9)]:
 loc=(xx,-15,4.75)
 k(cam,'location',loc,f)
 k(cam,'rotation_euler',(Vector((0,.77,zz))-Vector(loc)).to_track_quat('-Z','Y').to_euler(),f)
 cam.data.ortho_scale=sp;cam.data.keyframe_insert(data_path='ortho_scale',frame=f)
sc.render.use_persistent_data=True;sc.frame_start=1;sc.frame_end=101;sc.render.filepath=os.path.abspath('frames')+'/'
if arg=="preview":
 sc.cycles.samples=13
 sc.frame_set(80);sc.render.filepath='still.png';b.ops.render.render(write_still=True)
else:b.ops.render.render(animation=True)
