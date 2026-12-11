import sys, math, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "characters"))
from cast import draw_bot, CAST
from PIL import Image, ImageDraw, ImageFont
W,H=1080,1920; FPS=30
GREEN=(70,224,160); WHITE=(245,247,250); GREY=(150,170,178); RED=(255,84,84); YEL=(255,206,84)
F="/usr/share/fonts/opentype/inter/"
def font(w,s): return ImageFont.truetype(F+{"b":"Inter-Bold.otf","x":"Inter-ExtraBold.otf","m":"Inter-Medium.otf","k":"Inter-Black.otf"}[w],s)
MONO=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf",40)
def mkbase():
    im=Image.new("RGB",(W,H)); d=ImageDraw.Draw(im)
    for y in range(H):
        t=y/H; d.line([(0,y),(W,y)],fill=(int(8+6*t),int(20+28*t),int(28+28*t)))
    lab="THE AI SHOWDOWN  ·  CODING WEEK"; f=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf",30)
    tw=d.textlength(lab,font=f); x=(W-tw)/2
    d.rounded_rectangle([x-24,250,x+tw+24,300],radius=8,outline=GREEN,width=2); d.text((x,256),lab,font=f,fill=GREEN)
    ff=font("b",34); t="AI Made Usable"; tw=d.textlength(t,font=ff); d.text(((W-tw)/2,1700),t,font=ff,fill=GREY)
    return im
B=mkbase()
def center(d,y,text,f,fill):
    tw=d.textlength(text,font=f); d.text(((W-tw)/2,y),text,font=f,fill=fill)
def cap(d,t,y=1480):
    cf=font("x",54); tw=d.textlength(t,font=cf); x=(W-tw)/2
    d.rounded_rectangle([x-28,y-16,x+tw+28,y+78],radius=18,fill=(255,255,255)); d.text((x,y),t,font=cf,fill=(10,20,28))
def bubble(d,x,y,text,size=48,tail="down",col=(255,255,255),fg=(10,20,28)):
    f=font("x",size); lines=text.split("\n"); w=max(d.textlength(l,font=f) for l in lines); h=len(lines)*int(size*1.25)
    d.rounded_rectangle([x-w/2-30,y,x+w/2+30,y+h+36],radius=28,fill=col)
    if tail=="down": d.polygon([(x-20,y+h+34),(x+20,y+h+34),(x,y+h+70)],fill=col)
    for i,l in enumerate(lines):
        lw=d.textlength(l,font=f); d.text((x-lw/2,y+18+i*int(size*1.25)),l,font=f,fill=fg)
def ease(p): p=min(max(p,0),1); return 1-(1-p)**3
def pop(p): p=min(max(p,0),1); return 1+0.3*math.sin(p*math.pi)*(1-p)
def nametag(d,cx,y,who):
    n,c,_,_=CAST[who]; f=font("x",50); tw=d.textlength(n,font=f)
    d.rounded_rectangle([cx-tw/2-26,y,cx+tw/2+26,y+78],radius=16,fill=c); d.text((cx-tw/2,y+10),n,font=f,fill=(255,255,255) if who!="host" else (14,60,50))

def s_hook(t,dur):
    im=B.copy(); d=ImageDraw.Draw(im)
    z=1.15-0.15*ease(t/0.3)
    x0,x1=int(150-30*(z-1)*10),int(930+30*(z-1)*10)
    d.rounded_rectangle([x0,360,x1,760],radius=26,fill=(250,250,252))
    d.text((x0+40,395),"Checkout",font=font("x",56),fill=(20,24,30))
    d.text((x0+40,480),"Headphones x -2",font=font("m",46),fill=RED)
    pul=1+0.07*math.sin(t*14); f=font("k",int(118*pul)); s="−₹1000"; tw=d.textlength(s,font=f); d.text((x1-40-tw,600),s,font=f,fill=RED)
    draw_bot(im,540,1080,1.15,"host",t,expr="shock")
    bubble(d,540,790,"It PAYS the customer?!",50)
    cap(d,"Will AI catch this bug?")
    return im
def s_hello(t,dur):
    im=B.copy(); d=ImageDraw.Draw(im)
    draw_bot(im,540,1020,1.3,"host",t,expr="talk")
    bubble(d,540,470,"I'm Usable.\nI hid 5 traps\nin real code.",58)
    cap(d,"Meet the host: Usable")
    return im
LINES={"gpt":("smug","Easy. I know\neverything."),"claude":("sweat","Let me double-\ncheck… twice."),"gemini":("happy","Already\ndone!")}
def s_cast(t,dur):
    im=B.copy(); d=ImageDraw.Draw(im)
    order=["gpt","claude","gemini"]; seg=dur/3; i=min(2,int(t/seg)); lt=t-i*seg; who=order[i]
    drop=ease(lt/0.35); y=int(1050-(1-drop)*900)
    expr,line=LINES[who]
    draw_bot(im,540,y,1.35,who,t,expr=expr if lt>0.35 else "shock")
    if lt>0.3:
        s=pop((lt-0.3)/0.35); nametag(d,540,1400,who)
        bubble(d,540,470,line,int(58*min(s,1.15)))
    # mini line-up of already introduced
    for j in range(i):
        draw_bot(im,140+j*800 if j==0 else 940,1560,0.45,order[j],t,bounce=True)
    cap(d,CAST[who][3].split(".")[0]+".",y=1610) if False else None
    return im
TRAPS=[("STUCK AT 1",RED),("Paper → website",WHITE),("Beginner error",YEL),("−₹1000 price",RED),("180x fast… broken?",GREEN)]
def s_traps(t,dur):
    im=B.copy(); d=ImageDraw.Draw(im)
    draw_bot(im,540,1180,0.9,"host",t,expr="smug")
    for i,(txt,c) in enumerate(TRAPS):
        a=(t-0.15-i*0.55)
        if a<0: continue
        s=pop(a/0.3); f=font("x",int(52*min(s,1.2))); y=380+i*112
        tw=d.textlength(txt,font=f); d.rounded_rectangle([540-tw/2-26,y,540+tw/2+26,y+90],radius=18,fill=(10,30,38),outline=c,width=4)
        d.text((540-tw/2,y+14),txt,font=f,fill=c)
    cap(d,"5 traps. 3 AIs. 1 week.")
    return im
def s_who(t,dur):
    im=B.copy(); d=ImageDraw.Draw(im)
    for i,(w,e) in enumerate([("gpt","sweat"),("claude","shock"),("gemini","sweat")]):
        draw_bot(im,200+i*340,1050,0.78,w,t+i,expr=e)
        nametag(d,200+i*340,1300,w)
    s=pop(t/0.4); center(d,470,"Who falls",font("k",int(120*min(s,1.2))),WHITE); center(d,610,"for it?",font("k",int(120*min(s,1.2))),YEL)
    cap(d,"Comment your pick ↓")
    return im
def s_cta(t,dur):
    im=B.copy(); d=ImageDraw.Draw(im)
    draw_bot(im,540,1000,1.1,"host",t,expr="happy")
    center(d,400,"Round 1",font("k",110),GREEN); center(d,530,"Tomorrow · 6:30 PM",font("x",64),WHITE)
    d.rounded_rectangle([290,1330,790,1440],radius=55,fill=(230,40,40)); center(d,1355,"SUBSCRIBE",font("k",56),WHITE)
    cap(d,"Which AI do you trust? ↓",y=1520)
    return im
SCENES=[(s_hook,3.2),(s_hello,2.8),(s_cast,7.2),(s_traps,4.2),(s_who,3.4),(s_cta,3.2)]
if __name__=="__main__":
    out=sys.argv[1] if len(sys.argv)>1 else "fr"; os.makedirs(out,exist_ok=True); k=0; T=0; marks=[]
    for fn,dur in SCENES:
        marks.append((fn.__name__,round(T,2)))
        for i in range(int(dur*FPS)): fn(i/FPS,dur).save(f"{out}/{k:05d}.png"); k+=1
        T+=dur
    first=Image.open(f"{out}/00000.png")
    for i in range(6): first.save(f"{out}/{k:05d}.png"); k+=1
    print(marks,T,k)
