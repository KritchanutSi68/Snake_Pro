"""
generate_assets.py
Run this once to (re)generate all pixel-art sprites.
Requires: Pillow   (pip install Pillow)
"""
import os, random, math
from PIL import Image, ImageDraw

OUT = os.path.join(os.path.dirname(__file__), "assets", "images")
os.makedirs(OUT, exist_ok=True)
S = 40

def save(img, name):
    img.save(os.path.join(OUT, name)); print(f"  {name}")

def make_grass():
    img = Image.new("RGBA",(S,S),(72,148,30,255)); d=ImageDraw.Draw(img)
    random.seed(7)
    for _ in range(20):
        x,y=random.randint(1,S-3),random.randint(2,S-6); h=random.randint(5,11)
        c=(random.randint(50,90),random.randint(130,185),0,255)
        d.line([(x,y+h),(x,y)],fill=c,width=1)
    d.rectangle([0,0,S-1,S-1],outline=(55,125,15,100),width=1); save(img,"grass.png")

def make_snake_head():
    img=Image.new("RGBA",(S,S),(0,0,0,0)); d=ImageDraw.Draw(img)
    d.rounded_rectangle([2,5,S-2,S-5],radius=10,fill=(45,195,75,255),outline=(25,140,45,255),width=2)
    d.ellipse([22,8,33,19],fill=(255,255,255,255)); d.ellipse([22,21,33,32],fill=(255,255,255,255))
    d.ellipse([26,10,31,17],fill=(15,15,15,255));   d.ellipse([26,23,31,30],fill=(15,15,15,255))
    d.ellipse([28,11,30,13],fill=(255,255,255,200)); d.ellipse([28,24,30,26],fill=(255,255,255,200))
    d.line([(S-1,18),(S+5,14)],fill=(210,20,20,255),width=2)
    d.line([(S-1,18),(S+5,22)],fill=(210,20,20,255),width=2); save(img,"snake_head.png")

def make_snake_body():
    img=Image.new("RGBA",(S,S),(0,0,0,0)); d=ImageDraw.Draw(img)
    d.rounded_rectangle([3,6,S-3,S-6],radius=8,fill=(55,205,85,255),outline=(35,155,55,255),width=2)
    for i in range(3):
        x=7+i*10; d.arc([x,13,x+10,27],200,340,fill=(40,170,65,160),width=2)
    save(img,"snake_body.png")

def make_snake_tail():
    img=Image.new("RGBA",(S,S),(0,0,0,0)); d=ImageDraw.Draw(img)
    d.polygon([(3,S//2),(S-3,7),(S-3,S-7)],fill=(50,185,70,255),outline=(30,140,48,255)); save(img,"snake_tail.png")

def make_snake_corner():
    img=Image.new("RGBA",(S,S),(0,0,0,0)); d=ImageDraw.Draw(img)
    d.pieslice([0,0,S*2-6,S*2-6],180,270,fill=(55,205,85,255),outline=(35,155,55,255)); save(img,"snake_corner.png")

def make_apple():
    img=Image.new("RGBA",(S,S),(0,0,0,0)); d=ImageDraw.Draw(img)
    d.ellipse([5,11,S-5,S-3],fill=(215,25,25,255),outline=(155,8,8,255),width=2)
    d.ellipse([9,14,20,23],fill=(255,150,150,170))
    d.line([(S//2,11),(S//2,4)],fill=(75,45,15,255),width=3)
    d.line([(S//2,5),(S//2+7,2)],fill=(75,45,15,255),width=2)
    d.polygon([(S//2,6),(S//2+9,0),(S//2+11,7),(S//2+4,10)],fill=(45,175,25,255)); save(img,"apple.png")

def make_golden_apple():
    img=Image.new("RGBA",(S,S),(0,0,0,0)); d=ImageDraw.Draw(img)
    for r_off in range(5,0,-1):
        a=40+r_off*15; d.ellipse([5-r_off,11-r_off,S-5+r_off,S-3+r_off],outline=(255,220,50,a),width=2)
    d.ellipse([5,11,S-5,S-3],fill=(255,195,0,255),outline=(200,145,0,255),width=2)
    d.ellipse([9,14,20,23],fill=(255,240,150,200))
    d.line([(S//2,11),(S//2,4)],fill=(120,80,10,255),width=3)
    d.line([(S//2,5),(S//2+7,2)],fill=(120,80,10,255),width=2)
    d.polygon([(S//2,6),(S//2+9,0),(S//2+11,7),(S//2+4,10)],fill=(80,200,30,255))
    for sx,sy in [(8,9),(S-8,9),(S//2,3)]:
        d.line([(sx-3,sy),(sx+3,sy)],fill=(255,255,200,220),width=1)
        d.line([(sx,sy-3),(sx,sy+3)],fill=(255,255,200,220),width=1)
    save(img,"golden_apple.png")

def make_rock():
    img=Image.new("RGBA",(S,S),(0,0,0,0)); d=ImageDraw.Draw(img)
    d.ellipse([3,9,S-3,S-3],fill=(125,115,105,255),outline=(75,68,58,255),width=2)
    d.arc([7,11,23,25],210,340,fill=(175,165,152,200),width=3)
    d.line([(S//2,13),(S//2-4,S-11),(S//2+3,S-9)],fill=(65,58,48,180),width=1); save(img,"rock.png")

def make_bush():
    img=Image.new("RGBA",(S,S),(0,0,0,0)); d=ImageDraw.Draw(img)
    d.ellipse([0,11,24,S-1],fill=(30,115,18,255),outline=(18,75,8,255),width=1)
    d.ellipse([15,7,S,S-3],fill=(38,135,22,255),outline=(18,88,10,255),width=1)
    d.ellipse([8,5,S-3,S-7],fill=(48,155,28,255),outline=(22,96,13,255),width=1)
    for bx,by in [(11,15),(21,11),(18,21),(7,20)]:
        d.ellipse([bx,by,bx+5,by+5],fill=(195,25,25,255)); d.ellipse([bx+1,by+1,bx+3,by+3],fill=(255,120,120,180))
    save(img,"bush.png")

def make_log():
    img=Image.new("RGBA",(S,S),(0,0,0,0)); d=ImageDraw.Draw(img)
    d.rounded_rectangle([0,11,S,S-11],radius=7,fill=(134,85,40,255),outline=(95,55,18,255),width=2)
    for y in [17,21,25]: d.line([(5,y),(S-5,y)],fill=(110,68,28,155),width=1)
    d.ellipse([1,11,15,S-11],fill=(115,70,32,255),outline=(85,50,15,255),width=1)
    d.ellipse([3,13,12,S-13],fill=(155,95,48,195)); d.ellipse([5,15,10,S-15],fill=(120,70,30,160))
    save(img,"log.png")

def make_overlay():
    img=Image.new("RGBA",(800,640),(0,0,0,0)); d=ImageDraw.Draw(img)
    for y in range(640):
        a=int(185*(1-y/640)+125*(y/640)); d.line([(0,y),(800,y)],fill=(5,18,5,a))
    save(img,"overlay.png")

if __name__=="__main__":
    print("Generating assets...")
    make_grass(); make_snake_head(); make_snake_body(); make_snake_tail(); make_snake_corner()
    make_apple(); make_golden_apple(); make_rock(); make_bush(); make_log(); make_overlay()
    print("All assets generated ✓")
