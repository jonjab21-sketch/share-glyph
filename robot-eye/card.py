from PIL import Image, ImageDraw, ImageFont
W,H=1200,630
im=Image.new("RGB",(W,H),"#14110f")
d=ImageDraw.Draw(im)
f1=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf",86)
f2=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf",40)
f3=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf",30)
d.text((80,110),"what a robot sees",font=f1,fill="#f0c987")
d.text((80,215),"paste a page's tags. it draws the card,",font=f2,fill="#e8e2d8")
d.text((80,265),"or the grey box a stranger gets instead.",font=f2,fill="#e8e2d8")
# grey box
bx,by,bw,bh=80,360,520,200
d.rectangle([bx,by,bx+bw,by+bh],fill="#262626",outline="#3a332c")
for x in range(bx,bx+bw,20):
    d.line([(x,by),(x+20,by+bh)],fill="#2c2c2c",width=10)
d.text((bx+150,by+90),"no picture",font=f3,fill="#8a8a8a")
# card beside it
cx=bx+bw+40
d.rectangle([cx,by,cx+480,by+bh],fill="#1e2a30",outline="#3a332c")
d.rectangle([cx,by,cx+480,by+120],fill="#2f4a55")
d.text((cx+18,by+140),"Graber Forge: hand",font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",26),fill="#ffffff")
d.text((cx+18,by+175),"forged blades",font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",26),fill="#ffffff")
im.save("card.png","PNG")
print(im.size)
