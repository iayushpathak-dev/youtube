import math, subprocess, os
from PIL import Image, ImageDraw, ImageFont
W,H=1080,1920; FPS=30
BG_TOP=(8,20,28); BG_BOT=(14,48,56)
GREEN=(70,224,160); WHITE=(245,247,250); GREY=(150,170,178); RED=(255,84,84); YEL=(255,206,84)
F="/usr/share/fonts/opentype/inter/"
def font(w,s): return ImageFont.truetype(F+{"b":"Inter-Bold.otf","x":"Inter-ExtraBold.otf","m":"Inter-Medium.otf","k":"Inter-Black.otf"}[w],s)
MONO=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf",38)
MONOB=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf",38)
AI=[("ChatGPT",(22,110,84)),("Claude",(150,82,52)),("Gemini",(40,72,150))]

def mkbase():
    im=Image.new("RGB",(W,H)); d=ImageDraw.Draw(im)
    for y in range(H):
        t=y/H; d.line([(0,y),(W,y)],fill=tuple(int(BG_TOP[i]*(1-t)+BG_BOT[i]*t) for i in range(3)))
    lab="ROUND 1  ·  FIX MY BUG"
    f=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf",32)
    tw=d.textlength(lab,font=f); x=(W-tw)/2
    d.rounded_rectangle([x-24,250,x+tw+24,302],radius=8,outline=GREEN,width=2); d.text((x,257),lab,font=f,fill=GREEN)
    ff=font("b",34); t="AI Made Usable"; tw=d.textlength(t,font=ff); d.text(((W-tw)/2,1700),t,font=ff,fill=GREY)
    return im
B=mkbase()
def center(d,y,text,f,fill):
    tw=d.textlength(text,font=f); d.text(((W-tw)/2,y),text,font=f,fill=fill)
def cap(d,t,y=1430):
    cf=font("x",54); tw=d.textlength(t,font=cf); x=(W-tw)/2
    d.rounded_rectangle([x-28,y-16,x+tw+28,y+78],radius=18,fill=(255,255,255)); d.text((x,y),t,font=cf,fill=(10,20,28))
def ease(p): p=min(max(p,0),1); return 1-(1-p)**3
def pop(p): # overshoot scale
    p=min(max(p,0),1); return 1+0.25*math.sin(p*math.pi)*(1-p)

def counter(d,cx,cy,r,n,col,label_ok=None):
    d.rounded_rectangle([cx-r,cy-r,cx+r,cy+r],radius=int(r*0.25),fill=(6,14,20),outline=col,width=5)
    f=font("k",int(r*1.15)); t=str(n); tw=d.textlength(t,font=f); bb=f.getbbox(t)
    d.text((cx-tw/2,cy-(bb[1]+bb[3])/2),t,font=f,fill=WHITE)

# ---------- scenes (t in seconds, local) ----------
def s_stuck(t,dur):
    im=B.copy(); d=ImageDraw.Draw(im)
    z=1.18-0.18*ease(t/0.35)            # zoom punch on first frame
    counter(d,540,830,int(250*z),1,RED)
    d.arc([540-300,830-300,540+300,830+300],start=-90,end=-90+(t*360)%360,fill=RED,width=10)
    center(d,1170,"STUCK AT 1",font("k",104),RED)
    cap(d,"Can AI fix the bug every" if t<1.7 else "React beginner hits?")
    return im
CODE=["useEffect(() => {","  const id = setInterval(() => {","    setCount(count + 1);","  }, 1000);","  return () => clearInterval(id);","}, []);"]
def s_code(t,dur):
    im=B.copy(); d=ImageDraw.Draw(im)
    d.rounded_rectangle([70,520,1010,1060],radius=24,fill=(6,14,20),outline=(40,70,80),width=2)
    y=570
    for i,l in enumerate(CODE):
        bad=(i==2)
        if bad and t>0.6:
            a=0.5+0.5*math.sin(t*10); d.rounded_rectangle([90,y-10,990,y+52],radius=8,fill=(int(70+60*a),14,20))
        d.text((110,y),l,font=MONOB if bad else MONO,fill=(255,150,150) if bad and t>0.6 else WHITE); y+=78
    if t>1.2: center(d,1110,"count is always 0 in here",font("b",50),YEL)
    cap(d,"Same code. Same prompt. 3 AIs.")
    return im
FIX=["setCount((prevCount) => prevCount + 1)","setCount(c => c + 1)","setCount((prevCount) => prevCount + 1)"]
def s_battle(t,dur):
    im=B.copy(); d=ImageDraw.Draw(im)
    run_start=4.2
    for i,(name,col) in enumerate(AI):
        a=ease((t-i*0.7)/0.45)
        if a<=0: continue
        y=420+i*330; x=int(60+(1-a)*600)
        d.rounded_rectangle([x,y,x+960,y+290],radius=26,fill=(10,30,38),outline=col,width=4)
        d.rounded_rectangle([x+30,y+28,x+30+d.textlength(name,font=font("b",44))+40,y+96],radius=14,fill=col)
        d.text((x+50,y+38),name,font=font("b",44),fill=WHITE)
        fx=FIX[i]; fz=34 if len(fx)>25 else 40
        d.text((x+36,y+140),fx,font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf",fz),fill=GREEN)
        n=0 if t<run_start else min(5,1+int((t-run_start)/0.75))
        counter(d,x+850,y+75,55,n,GREEN if n>=2 else GREY)
        if n>=5:
            s=pop((t-run_start-3.0)/0.4); f=font("k",int(64*s)); d.text((x+700,y+190),"✓ works",font=font("x",44),fill=GREEN)
    cap(d,"Their fixes…" if t<run_start else ("I ran all 3 for real" if t<run_start+2.5 else "1, 2, 3, 4, 5… ✓"))
    return im
def s_score(t,dur):
    im=B.copy(); d=ImageDraw.Draw(im)
    center(d,470,"SCORE /10",font("x",60),GREY)
    for i,(name,col) in enumerate(AI):
        a=ease((t-i*0.25)/0.35)
        y=600+i*190
        d.rounded_rectangle([140,y,940,y+150],radius=24,fill=col)
        d.text((190,y+40),name,font=font("x",64),fill=WHITE)
        if a>0:
            s=pop((t-i*0.25)/0.4); f=font("k",int(96*s)); tw=d.textlength("10",font=f); d.text((890-tw,y+75-int(52*s)),"10",font=f,fill=WHITE)
    if t>1.0:
        s=pop((t-1.0)/0.45); center(d,1210,"3-WAY TIE",font("k",int(120*s)),YEL)
    cap(d,"All 3 nailed it. Same fix.")
    return im
NOTES=[("Gemini","Shortest answer. Zero fluff.",(40,72,150)),("Claude","Fix + why in 2 lines.",(150,82,52)),("ChatGPT","Threw in a bonus interview tip.",(22,110,84))]
def s_notes(t,dur):
    im=B.copy(); d=ImageDraw.Draw(im)
    center(d,470,"But the answers felt different",font("x",56),WHITE)
    for i,(n,txt,col) in enumerate(NOTES):
        a=ease((t-0.3-i*0.8)/0.4)
        if a<=0: continue
        y=620+i*230; x=int(80+(1-a)*-700)
        d.rounded_rectangle([x,y,x+920,y+190],radius=24,fill=(10,30,38),outline=col,width=4)
        d.text((x+40,y+30),n,font=font("x",54),fill=WHITE); d.text((x+40,y+105),txt,font=font("m",44),fill=GREY)
    cap(d,"Which style do you like? ↓" if t>2.4 else "Same fix, different style")
    return im
def s_cta(t,dur):
    im=B.copy(); d=ImageDraw.Draw(im)
    center(d,520,"Too easy?",font("k",120),WHITE)
    center(d,700,"Tomorrow: I draw a",font("x",72),GREEN)
    center(d,800,"website on PAPER.",font("x",72),GREEN)
    if t>1.0:
        s=pop((t-1.0)/0.4); center(d,980,"Who wins Round 2?",font("x",int(70*s)),YEL)
    d.rounded_rectangle([290,1140,790,1250],radius=55,fill=(230,40,40)); center(d,1165,"SUBSCRIBE",font("k",56),WHITE)
    cap(d,"Comment your pick ↓")
    return im
SCENES=[(s_stuck,3.0),(s_code,3.4),(s_battle,8.6),(s_score,3.6),(s_notes,4.0),(s_cta,4.0)]
if __name__=="__main__":
    os.makedirs("fr",exist_ok=True); k=0; marks=[]; T=0
    for fn,dur in SCENES:
        marks.append((fn.__name__,T)); n=int(dur*FPS)
        for i in range(n):
            fn(i/FPS,dur).save(f"fr/{k:05d}.png"); k+=1
        T+=dur
    # loop tail: blend back to frame 0 look (last 6 frames = first frame)
    first=Image.open("fr/00000.png")
    for i in range(6): first.save(f"fr/{k:05d}.png"); k+=1
    print(marks,"total",T, "frames",k)
