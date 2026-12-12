"""Produce the Q-CoTrust short from the MuJoCo replay and matched runs.
Runtime: Python with Pycairo, FFmpeg and the DM Sans and Barlow Condensed fonts.
Run from the repository root with python media/highlight/build_film.py.
"""
import csv
import math
import subprocess as sp
import tempfile
import wave
from array import array
from collections import Counter
from pathlib import Path
import cairo

OUT = Path(__file__).resolve().parent
ROOT = OUT.parents[1]
W,H,FPS = 1280,720,24
paper, purple, mint, gold, dim = 'FAF9FF','CFB0FF','68E5CC','FFD48D','C5C4DE'
night, panel, violet = '15152C','23223F','34215A'
video = OUT/'Q-CoTrust-30s.mp4'
rows=list(csv.DictReader((ROOT/'results/adoption_validation/trained_grid.csv').open()))
counts=Counter('full' if float(r['sim95_low'])>0 else 'classical' if float(r['sim95_high'])<0 else 'unclear' for r in rows)
assert counts == dict(full=9,classical=24,unclear=57)
local=4.1*.75-2.1
pair=4.1*(.5+math.sqrt(2)/4)-2.1-.055
expert=4.1*.96-2.1
assert local < expert-.50 < pair < expert-.30

def rgb(code):
    return [int(code[i:i+2],16)/255 for i in (0,2,4)]
def paint(color,alpha=1):
    g.set_source_rgba(*rgb(color),alpha)
def box(x,y,w,h,r,col,alpha=1,clip=False):
    r=min(r,h/2,w/2)
    g.new_sub_path()
    for i,(a,b) in enumerate([(x+w-r,y+r),(x+w-r,y+h-r),(x+r,y+h-r),(x+r,y+r)]):
        g.arc(a,b,r,(i-1)*math.pi/2,i*math.pi/2)
    g.close_path()
    if clip:g.clip()
    else:paint(col,alpha);g.fill()
def dot(x,y,r,col,a=1):
    g.arc(x,y,r,0,math.tau);paint(col,a);g.fill()
def line(x,y,u,v,col,w=2,alpha=1):
    g.move_to(x,y);g.line_to(u,v);g.set_line_width(w);paint(col,alpha);g.stroke()
def text(x,y,s,size=32,col=paper,weight=1,align=0,display=False,alpha=1):
    g.select_font_face('Barlow Condensed' if display else 'DM Sans',0,weight)
    g.set_font_size(size)
    ext=g.text_extents(s)
    x-=align*ext.x_advance
    assert x>0 and x+ext.x_advance<1280,(s,x,ext.x_advance)
    g.move_to(x,y);paint(col,alpha);g.show_text(s)
def ease(x):
    x=max(0,min(1,x))
    return x*x*(3-2*x)
def base(name,n):
    gr=cairo.LinearGradient(0,0,W,H)
    gr.add_color_stop_rgb(0,*rgb('201831'));gr.add_color_stop_rgb(.58,*rgb(night));gr.add_color_stop_rgb(1,*rgb('122C37'))
    g.set_source(gr);g.paint()
    for i in range(3):
        a,b=[(67,66),(83,40),(99,66)][i];c,d=[(83,40),(99,66),(67,66)][i]
        line(a,b,c,d,purple,2);dot(a,b,4,[mint,purple,gold][i])
    text(117,66,'Q-CoTrust',32)
    text(1214,64,f'0{n}   /   '+name,24,purple,1,1)
    line(65,92,1215,92,dim,1,.3)
    for i,(l,r) in enumerate([(0,6),(6,10.5),(10.5,17),(17,22.5),(22.5,30)]):
        x=65+38.5*l;w=(r-l)*38.5-6
        box(x,674,w,5,2,dim,.21)
        if t>l:box(x,674,w*min(1,(t-l)/(r-l)),5,2,mint)
def opening():
    base('HUMAN–AI COORDINATION',1)
    data=bytearray(dec.stdout.read(640*388*4))
    pic=cairo.ImageSurface.create_for_data(data,cairo.FORMAT_RGB24,640,388)
    g.save()
    box(585,189,630,388,24,panel,clip=True)
    g.set_source_surface(pic,580,189);g.paint();g.restore()
    text(65,146,'Should the supervisor pay for a quantum pair?',46)
    for j,(cx,cy,c) in enumerate([(313,300,purple),(200,457,mint),(426,457,gold)]):
        pct=ease((t-j*.35+.65)/1.65)
        dot(cx,cy,145,c,.07+pct*.075)
        g.arc(cx,cy,145,-math.pi/2,math.tau*pct-math.pi/2)
        paint(c,.95);g.set_line_width(2.7);g.stroke()
    for x,y,title,l,c in [(313,240,'AI','Local rules',purple),(157,469,'Economics','Payoff',mint),(468,469,'Quantum','physics',gold)]:
        text(x,y,title,27,c,1,.5)
        text(x,y+31,l,23,paper,0,.5)
    text(313,391,'Buy?',25,paper,1,.5,False,ease((t-.9)/.6))
    text(899,621,'Two robots must meet before an update arrives.',26,dim,0,.5)
def roles():
    base('ROLE-SEPARATED BENCHMARK',2)
    text(64,203,'Who decides whether to use the pair?',72,display=True)
    age=t-6
    line(185,337,1095,337,dim,3,.32)
    line(185,337,185+910*ease(age/3),337,mint,4)
    for i,(letter,job,detail,color) in enumerate([
        ('A','Set the policy','Choose a local rule.',purple),
        ('I','Supply the pair','Check availability.',gold),
        ('T','Choose a route','Apply safeguards.',mint)]):
        x=209+431*i
        pulse=ease((age-i*.83+.16)/.65)
        dot(x,337,69+12*pulse,color,.1)
        dot(x,337,57,panel)
        dot(x,337,57,color,pulse)
        text(x,358,letter,61,night if pulse>.48 else paper,1,.5)
        text(x,487,job,38,paper,1,.5)
        text(x,537,detail,28,dim,0,.5)
    text(640,626,'Compare teams with the same access to expert review.',31,mint,1,.5)
def choose():
    base('RQ1   /   PROOF     +     LEAN 4 AND MATHLIB CHECKS',3)
    age=t-10.5
    k=ease((age-2.55)/.82)
    fee=.50-.20*k
    text(63,183,'One office case. What if review gets cheaper?',69,display=True)
    text(65,246,'Pair price  0.055',29,purple)
    text(410,246,'Expert accuracy  96%',29,dim)
    text(840,246,f'Review fee  {fee:.2f}',31,gold)
    marks=[('Local',local,dim),('Pair',pair,purple),('Review',expert-fee,mint)]
    for i,(label,val,c) in enumerate(marks):
        y=321+85*i
        text(65,y+10,label,32)
        box(245,y-17,698,34,8,panel)
        box(245,y-17,val/1.60*698*ease(.08+age/.68),34,8,c)
        text(1130,y+11,f'{val:.5f}',32,c,1,1)
        if val==max(j[1] for j in marks):
            line(1163,y,1173,y+10,c,5);line(1173,y+10,1193,y-13,c,5)
    text(245,552,'Expected net points per case',24,dim,0)
    if k==0:text(65,632,'Use the pair. It leads by just 0.00857 points.',36,purple)
    elif k==1:text(65,632,'Choose review. The expert now earns more.',36,mint)
    else:text(65,632,'Only the review fee changes.',36,gold)
def example():
    base('RQ2   /   COUNTEREXAMPLE     +     Z3 CHECK',4)
    text(64,187,'The robots meet more often. Does it pay?',64,display=True)
    a,b=5/9,1/3+.96/4
    change=4.1*(b-a)-.085
    assert abs(change+109/9000)<1e-10
    text(66,244,'One available pair at 96% visibility',30,dim,0)
    for i,(label,prob,col) in enumerate([('Local plan',a,mint),('Shared pair',b,purple)]):
        y=329+82*i
        text(65,y,label,32,col)
        box(312,y-26,671,31,6,panel)
        box(312,y-26,671*prob*ease((t-17+.4)/1.1),31,6,col)
        text(1020,y,f'{prob:.2%}',36,col)
    text(65,510,'Extra meetings add 0.07289 points. Using the pair costs 0.085.',31,paper,0)
    text(65,610,'Net change   −0.01211 points. Keep the local plan.',39,gold,1,0,False,ease((t-18.1)/.5))
def findings():
    base('RQ3   /   CONTROLLED SIMULATIONS',5)
    age=t-22.5
    text(64,186,'The full system led in 9 of 90 settings',69,display=True)
    text(65,242,'Both teams had the same safeguards and access to review.',31,dim,0)
    colors=[mint]*counts['full']+[purple]*counts['classical']+['5B617D']*counts['unclear']
    for i,c in enumerate(colors):
        x,y=83+(i%15)*40,308+(i//15)*41
        dot(x,y,13,'41415B')
        s=ease((age-i*.026)/.4)
        dot(x,y,13*s,c)
    for i,(k,label,c) in enumerate([('full','Full system leads',mint),('classical','Classical team leads',purple),('unclear','Inconclusive',dim)]):
        text(809,338+i*83,str(counts[k]),52,c,1,1)
        text(843,334+i*83,label,30,paper,0)
    text(65,568,'One dot per setting   /   Simultaneous 95% intervals',24,dim,0)
    text(65,636,'Use a pair only when it beats the best alternative after costs.',34,mint,1,0,False,ease((age-3.1)/.65))

def soundtrack(dest):
    rate=24000
    samples=array('h',[0])*(rate*30)
    for n in range(60):
        start=int(n*.5*rate)
        harmony=[(50,57,62,66,69),(47,54,62,66,71),(43,50,59,62,69),(45,52,61,64,69)][n//8%4]
        notes=[(harmony[[2,4,3,2,4,3,1,3][n%8]],.035,1.3)]
        if n%4==0:notes.extend([(harmony[0],.052,2.4),(harmony[1],.031,2.2)])
        for midi,volume,duration in notes:
            w=math.tau*440*2**((midi-69)/12)/rate
            for j in range(min(len(samples)-start,int(duration*rate))):
                u=j/rate
                env=min(1,u/.03)*math.exp(-3.3*u/duration)*min(1,(duration-u)*5,(len(samples)-start-j)/rate)
                samples[start+j]+=int(32767*volume*env*(math.sin(w*j)+.18*math.sin(2*w*j)))
    with wave.open(str(dest),'wb') as w:
        w.setparams((1,2,rate,0,'NONE','uncompressed'));w.writeframes(samples.tobytes())

if __name__=='__main__':
    with tempfile.TemporaryDirectory() as td:
        tmp=Path(td);audio=tmp/'piano.wav';silent=tmp/'visual.mp4'
        soundtrack(audio)
        dec=sp.Popen(['ffmpeg','-loglevel','error','-i',str(ROOT/'docs/tutorials/robot-101/replay.mp4'),'-vf','scale=640:388','-pix_fmt','bgr0','-f','rawvideo','-'],stdout=sp.PIPE)
        enc=sp.Popen(['ffmpeg','-loglevel','error','-y','-f','rawvideo','-s','1280x720','-pix_fmt','bgr0','-r',str(FPS),'-i','-','-c:v','libx264','-threads','4','-preset','veryfast','-crf','18','-pix_fmt','yuv420p',str(silent)],stdin=sp.PIPE)
        for frame in range(FPS*30):
            t=frame/FPS
            surface=cairo.ImageSurface(cairo.FORMAT_RGB24,W,H)
            g=cairo.Context(surface)
            if t<6:opening()
            elif t<10.5:roles()
            elif t<17:choose()
            elif t<22.5:example()
            else:findings()
            for cut in (6,10.5,17,22.5,30):
                if abs(t-cut)<.18:box(0,0,W,H,0,night,.95*(1-ease(abs(t-cut)/.18)))
            surface.flush()
            enc.stdin.write(surface.get_data())
        dec.stdout.close();enc.stdin.close()
        assert (dec.wait(),enc.wait())==(0,0)
        sp.run(['ffmpeg','-y','-loglevel','error','-i',str(silent),'-i',str(audio),'-i',str(OUT/'narration.srt'),'-map','0:v','-map','1:a','-map','2:s','-c:v','copy','-c:a','aac','-b:a','96k','-c:s','mov_text','-metadata:s:s:0','language=eng','-movflags','+faststart',str(video)],check=True)
        filters='fps=9,scale=800:450:flags=lanczos,split[v][p];[p]palettegen=max_colors=176[p1];[v][p1]paletteuse=dither=bayer:bayer_scale=4:diff_mode=rectangle'
        sp.run(['ffmpeg','-loglevel','error','-y','-i',str(video),'-filter_complex_threads','2','-filter_complex',filters,'-loop','0',str(video.with_suffix('.gif'))],check=True)
        sp.run(['ffmpeg','-loglevel','error','-y','-ss','2.65','-i',str(video),'-frames:v','1','-q:v','2',str(OUT/'cover.jpg')],check=True)
