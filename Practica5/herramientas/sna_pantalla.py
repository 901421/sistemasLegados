import sys
from PIL import Image
sna=open(sys.argv[1],'rb').read(); ram=open(sys.argv[2],'rb').read()
HW={0:(128,128,128),1:(128,128,128),2:(0,255,128),3:(255,255,128),4:(0,0,128),5:(255,0,128),6:(0,128,128),7:(255,128,128),8:(255,0,128),9:(255,255,128),10:(255,255,0),11:(255,255,255),12:(255,0,0),13:(255,0,255),14:(255,128,0),15:(255,128,255),16:(0,0,128),17:(0,255,128),18:(0,255,0),19:(0,255,255),20:(0,0,0),21:(0,0,255),22:(0,128,0),23:(0,128,255),24:(128,0,128),25:(128,255,128),26:(128,255,0),27:(128,255,255),28:(128,0,0),29:(128,0,255),30:(128,128,0),31:(128,128,255)}
pal=[HW[sna[0x2f+i]&31] for i in range(17)]
mode=sna[0x40]&3; crtc=sna[0x43:0x43+18]
r1,r6,r9,r12,r13=crtc[1],crtc[6],crtc[9],crtc[12],crtc[13]
page=((r12>>4)&3)*0x4000; off=(((r12&3)<<8)|r13)*2
print('modo',mode,'R1',r1,'R6',r6,'R9',r9,'pagina',hex(page),'offset',off,'paleta',[hex(sna[0x2f+i]) for i in range(17)])
ppb={0:2,1:4,2:8}[mode]; W=r1*2*ppb; H=r6*(r9+1)
img=Image.new('RGB',(W,H))
for row in range(r6):
  for l in range(r9+1):
    for c in range(r1*2):
      a=page+((off+row*r1*2+c)&0x7ff)+l*0x800
      b=ram[a]
      for p in range(ppb):
        if mode==1: v=((b>>(7-p))&1)|(((b>>(3-p))&1)<<1)
        elif mode==0: v=[((b>>7)&1)|((b>>3)&1)<<1|((b>>5)&1)<<2|((b>>1)&1)<<3,((b>>6)&1)|((b>>2)&1)<<1|((b>>4)&1)<<2|((b>>0)&1)<<3][p]
        else: v=(b>>(7-p))&1
        img.putpixel((c*ppb+p,row*(r9+1)+l),pal[v])
img=img.resize((W*(2 if mode==1 else (4 if mode==0 else 1)),H*2),Image.NEAREST)
img.save(sys.argv[3])
