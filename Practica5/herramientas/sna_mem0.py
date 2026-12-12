import sys
d=open(sys.argv[1],'rb').read()
n=int.from_bytes(d[0x104:0x108],'little'); c=d[0x108:0x108+n]
out=bytearray(); i=0
while i<len(c):
    b=c[i]
    if b==0xE5:
        cnt=c[i+1]
        if cnt==0: out.append(0xE5); i+=2
        else: out+=bytes([c[i+2]])*cnt; i+=3
    else: out.append(b); i+=1
print(len(c),len(out),len(d)==0x108+n)
open(sys.argv[2],'wb').write(out)
