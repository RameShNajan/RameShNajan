"""Regenerate assets with Python 3.10+ and Pillow 10+. Run from this folder."""
import csv
import math
import calendar
from functools import lru_cache
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

rows = list(csv.DictReader(open("monthly.csv", encoding="utf8")))
sales = [int(row["revenue_usd"]) for row in rows]
orders = [int(row["orders"]) for row in rows]
months = [calendar.month_abbr[int(row["month"][-2:])].upper() for row in rows]
scale = 2
mint, white, muted = "#55F4C4", "#F4F8FF", "#A4B8D1"
navy, grid, blue = "#081323", "#243953", "#739AFF"

@lru_cache(None)
def font(size, bold):
    face = "DejaVuSans" + ("-Bold" if bold else "") + ".ttf"
    return ImageFont.truetype(face, size * scale)

def coords(values):
    return tuple(round(x * scale) for x in values)

def frame(t):
    canvas = Image.new("RGB", coords((1200, 420)), navy)
    d = ImageDraw.Draw(canvas)
    def label(x,y,value,size,color=white,bold=False,anchor="lm"):
        d.text(coords((x,y)), value, fill=color, font=font(size,bold), anchor=anchor)
    def line(points,color,width=1):
        d.line(coords(points), color, width*scale, joint="curve")
    def circle(x,y,r,color):
        d.ellipse(coords((x-r,y-r,x+r,y+r)),color)
    def box(rect,r,color):
        d.rounded_rectangle(coords(rect),r*scale,color)

    # A travelling wave of dots, sampled on a regular mesh.
    for j in range(16):
        for i in range(68):
            x = i*7
            y = 313+j*5 + 32*math.sin(x/68+j*.14-2*math.pi*t) + 12*math.cos(x/39+j*.2+2*math.pi*t)
            intensity = (1-x/490)**.6 * (.45+.55*math.cos(j*.26)**2)
            color = tuple(round(a+(b-a)*intensity) for a,b in zip((8,19,35),(61,221,202)))
            circle(x,y,1.45,color)
    for i,h in enumerate([9,19,14,26]):
        box((44+i*7,65-h,48+i*7,65),2,mint)
    label(85,54,"A N A L Y T I C S    /    P O R T F O L I O",13,mint,True)
    label(40,144,"Data Analyst",54,white,True)
    label(44,204,"Revenue, orders and average order value",19,muted)
    box((485,22,1178,398),22,"#101F34")
    label(516,58,"Monthly revenue",20,white,True)
    label(1146,58,"2025   /   SAMPLE DATA",13,muted,True,"rm")
    # Hold each month briefly, then ease into the next observation.
    position = t*12 + .5
    idx = int(position)
    u = min(1,(position-idx)*2)
    p = min(11,max(0,idx-1+u*u*(3-2*u)))
    active = round(p)
    label(514,107,f"${sales[active]:,}",36,mint,True)
    label(1146,105,f"{months[active]}    /    {orders[active]:,} orders",18,white,True,"rm")
    xs = [587+i*49 for i in range(12)]
    ys = [340-v*.0019 for v in sales]
    for k in range(5):
        y=340-47.5*k
        line((575,y,1146,y),grid)
        label(560,y,f"${25*k}k" if k else "$0",13,muted,False,"rm")
    for i,(x,y) in enumerate(zip(xs,ys)):
        box((x-10,y,x+10,340),4,"#255768" if i==active else "#1B3350")
        label(x,367,months[i],12,mint if i==active else muted,True,"mm")
    points=list(zip(xs,ys))
    line([v for pt in points for v in pt],blue,3)
    left=min(10,int(p))
    cx=xs[0]+49*p
    cy=ys[left]+(ys[left+1]-ys[left])*(p-left)
    line([v for pt in points[:left+1]+[(cx,cy)] for v in pt],mint,3)
    for i,(x,y) in enumerate(points):
        circle(x,y,4,mint if i<=p else blue)
    for y in range(340,round(cy),-7):
        line((cx,y,cx,y-3),mint)
    circle(cx,cy,12+2*math.sin(t*24*math.pi),"#236862")
    circle(cx,cy,7,mint)
    circle(cx,cy,3,navy)
    return canvas.resize((1200,420),Image.Resampling.LANCZOS)

if __name__ == "__main__":
    Path("assets").mkdir(exist_ok=True)
    still=frame(11.5/12)
    still.save("assets/dashboard.png")
    palette=still.quantize(192)
    frames=[frame(i/144).quantize(palette=palette,dither=Image.Dither.NONE) for i in range(144)]
    frames[0].save("assets/dashboard.gif",save_all=True,append_images=frames[1:],
                   duration=50,loop=0,optimize=True)
