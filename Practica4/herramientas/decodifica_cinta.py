#!/usr/bin/env python3
"""Decodificador adaptativo de grabaciones de ZX Spectrum (Practica 4).

Uso: decodifica_cinta.py GRABACION.wav [--desde S] [--hasta S] [--guarda BLOQUES.pkl]

Para grabaciones sin agudos, en las que fallan los conversores por cruces por
cero. En cada bloque ajusta un filtro que deshace la deformacion (minimos
cuadrados sobre la propia grabacion) y busca la secuencia de bits mas probable
(programacion dinamica). Solo velocidad estandar; necesita gcc.

Resultado de cada bloque:
  OK     XOR correcto en una unica variante, la mas votada, y con duracion posible
  DEBIL  XOR correcto pero sin longitud conocida o con variantes que compiten:
         puede ser casualidad (un XOR de 8 bits acierta por azar 1 de cada 256)
  MAL    XOR incorrecto
"""
import argparse, ctypes, os, pickle, subprocess, tempfile
from collections import Counter
from fractions import Fraction
from multiprocessing import Pool
import numpy as np
from scipy.io import wavfile
from scipy.linalg import solve_toeplitz
from scipy.ndimage import uniform_filter1d
from scipy.signal import resample_poly,butter,sosfiltfilt,fftconvolve

FUENTE_C=r"""#include <stdlib.h>
// y, n, longitudes de medio ciclo h0,h1 +-w; salida: L[n] duracion del bit que termina en n
int dp(const double*y,int n,int h0,int h1,int w0,int w1,double pen,int s0,int win,int*starts,int*bits,double*bc){
 double*P=malloc((n+1)*8),*C=malloc((n+1)*8);int*B=malloc((n+1)*4);
 P[0]=0;for(int i=0;i<n;i++)P[i+1]=P[i]+y[i];
 for(int i=0;i<=n;i++){C[i]=(i>=s0&&i<=s0+win)?0:-1e18;B[i]=0;
  if(i>s0+win)for(int k=0;k<2;k++){int h=k?h1:h0,w=k?w1:w0;for(int l=2*h-2*w;l<=2*h+2*w;l++){int a=i-l;if(a<0||C[a]<-1e17)continue;
   int m=a+l/2;double e=(double)(l-2*h)/(2*w);double s=P[m]-P[a]-(P[i]-P[m])-.5*l-pen*e*e+C[a];
   if(s>C[i]){C[i]=s;B[i]=k?-l:l;}}}}
 // el final es el mejor de la ultima ventana
 int e=n;double best=-1e18;for(int i=n-2*h1-4;i<=n;i++)if(C[i]>best){best=C[i];e=i;}
 int c=0;while(e>s0+win&&B[e]){int l=abs(B[e]);bits[c]=B[e]<0;e-=l;starts[c]=e;c++;}
 *bc=best;free(P);free(C);free(B);return c;}
"""
fs=88200;K=220

def compila():
  with tempfile.TemporaryDirectory() as d:
    with open(d+'/v.c','w') as g: g.write(FUENTE_C)
    subprocess.run(['gcc','-O2','-shared','-fPIC','-o',d+'/v.so',d+'/v.c'],check=True)
    return ctypes.CDLL(d+'/v.so')
L=compila()

def dp(y,s0=0,win=100,pen=8.):
  y=np.ascontiguousarray(y,float);n=len(y);st=np.zeros(n//30,np.int32);bi=st.copy();bc=ctypes.c_double()
  c=L.dp(y.ctypes.data_as(ctypes.c_void_p),n,21,42,3,5,ctypes.c_double(pen),s0,win,st.ctypes.data_as(ctypes.c_void_p),bi.ctypes.data_as(ctypes.c_void_p),ctypes.byref(bc))
  return st[:c][::-1],bi[:c][::-1],bc.value/n
def sq(st,bi,n):
  z=np.zeros(n);e=list(st[1:])+[min(n,st[-1]+(84 if bi[-1] else 42))]
  for a,b in zip(st,e): m=a+(b-a)//2;z[a:m]=1;z[m:b]=-1
  return z
def fit(x,z):
  n=len(x);N=1<<int(np.ceil(np.log2(2*n)));F=np.fft.rfft(x,N);G=np.fft.rfft(z,N)
  r=np.fft.irfft(abs(F)**2,N)[:2*K+1].copy();r[0]*=1.0003
  cc=np.fft.irfft(G*np.conj(F),N);c=np.r_[cc[-K:],cc[:K+1]]
  return solve_toeplitz(r,c)
def eq(x,h): return fftconvolve(x,h)[K:K+len(x)]

def prepara(ruta,desde,hasta):
  global sr,x,w,b,pil
  sr,x=wavfile.read(ruta,mmap=True)
  if x.ndim==1: x=x[:,None]
  x=x[int(desde*sr):int(hasta*sr) if hasta else None,0]/32768.
  w=sosfiltfilt(butter(3,[300,5000],'band',fs=sr,output='sos'),x);b=sosfiltfilt(butter(3,[740,920],'band',fs=sr,output='sos'),x)
  N=int(.05*sr);n=len(x)//N;Wr=w[:n*N].reshape(n,N).std(1)+1e-9;B=b[:n*N].reshape(n,N).std(1)
  P=(B>.88*Wr)&(Wr>10**(-65/20));pil=[];k=0
  while k<n:
    if P[k]:
      j=k
      while j<n and P[j:j+3].any(): j+=1
      if (j-k)*.05>=.9: pil.append([k*.05,j*.05])
      k=j
    k+=1
  m=[]
  for p in pil:
    if m and p[0]-m[-1][1]<.6 and not (p[1]-p[0]<.0): 
      m[-1][1]=p[1]
    else: m.append(p)
  pil=m

def speed(a,c):
  s=b[int((a+.2)*sr):int((c-.1)*sr)];z=np.where((s[:-1]<0)&(s[1:]>=0))[0]
  return np.median(np.diff(z[::10]))/10/sr*1e6/1238.8

def job(q):
  i,(a,c)=q;nx=pil[i+1][0] if i+1<len(pil) else len(x)/sr
  sp=speed(a,c);t0=c-.3
  seg=x[int(t0*sr):int(nx*sr)]
  fr=Fraction(2/sp).limit_denominator(60);X=resample_poly(seg,fr.numerator,fr.denominator)
  X=sosfiltfilt(butter(2,60,'high',fs=fs,output='sos'),X);X=sosfiltfilt(butter(4,9000,fs=fs,output='sos'),X)
  lev=np.sqrt(uniform_filter1d(X**2,int(.03*fs)));ref=np.median(lev[:int(.2*fs)])
  act=lev>.12*ref
  # fin: primer hueco >0.15 s tras el piloto
  e=len(X);run=0
  step=int(.01*fs)
  for k in range(int(.35*fs),len(X),step):
    run=0 if act[k] else run+1
    if run>=15: e=k-15*step+int(.02*fs);break
  X=X[:e]/(lev[:e]+.03*ref)
  if len(X)<int(.4*fs): return dict(t=a,p=c,sp=sp,st='corto')
  i0=int(.35*fs);best=None
  for ini in range(3):
    y=X if ini==0 else -X if ini==1 else -np.gradient(X);y=y/np.std(y)
    sl=slice(i0,min(len(X),i0+6*fs))
    for _ in range(8):
      st,bi,sc=dp(y[sl])
      if len(bi)<20: break
      z=sq(st,bi,len(y[sl]));h=fit(X[sl],z);y=eq(X,h)
    if len(bi)<20: continue
    cor=np.corrcoef(y[sl],z)[0,1]
    if best is None or cor>best[0]: best=(cor,h)
  if best is None:return dict(t=a,p=c,sp=sp,st='sin bits',dur=e/fs)
  cands=[]
  # adaptacion por tramos
  def adapt(X,h,T,it):
    y=eq(X,h)
    for _ in range(it):
      st,bi,sc=dp(y[i0:]);z=sq(st,bi,len(y)-i0);y2=np.zeros(len(y));ww=np.zeros(len(y));H=int(T*fs)//2
      for s in range(i0,len(X),H):
        s2=min(len(X),s+2*H)
        if s2-s<fs: s=max(i0,s2-2*H)
        if s2-s<fs//3 : continue
        hh=fit(X[s:s2],z[s-i0:s2-i0]);tri=np.interp(np.arange(s2-s),[0,(s2-s)/2,s2-s],[.01,1,.01]);y2[s:s2]+=tri*eq(X[s:s2],hh);ww[s:s2]+=tri
      y2[ww==0]=eq(X,h)[ww==0];ww[ww==0]=1;y=y2/ww
    return y
  for T,it in((0,0),(8,3),(3,3)):
    y=eq(X,best[1]) if it==0 else adapt(X,best[1],T,it)
    for pen in(8.,20.):
     gst,gb,_g=dp(y,int(.26*fs),int(.14*fs),pen)
     for s0 in np.arange(.28,.34,.002):
      hs_,hb,sc=dp(y[:int(1.2*fs)],int(s0*fs),int(.002*fs),pen)
      if len(hb)<16: continue
      com=[(u,v) for u in range(len(hs_)//3,len(hs_)*2//3) for v in (np.searchsorted(gst,hs_[u]),) if v<len(gst) and gst[v]==hs_[u]]
      if com: u,v=com[len(com)//2];bi=np.r_[hb[:u],gb[v:]]
      else: bi=hb
      for o in range(3):
       by=np.packbits(bi[o:o+(len(bi)-o)//8*8].astype(np.uint8))
       if by[0] not in(0,255): continue
       cs=np.bitwise_xor.accumulate(by)
       cands.append((by.tobytes(),sc,cs[-1]==0 or (len(cs)>2 and cs[-2]==0)))
  d=dict(t=a,p=c,sp=sp,cor=best[0],dur=e/fs-.3,gap=len(seg)/sr-.3-(e/fs*sp-.3))
  C=Counter(q[0] for q in cands);d['cands']=C.most_common(200);d['st']='ok'
  return d

def xor(by): return int(np.bitwise_xor.reduce(np.frombuffer(by,np.uint8)))

def desplaza(by,k):
  """Copia con k bits menos (k>0) o k ceros mas (k<0) al principio."""
  u=np.unpackbits(np.frombuffer(by,np.uint8))
  u=u[k:] if k>=0 else np.r_[np.zeros(-k,np.uint8),u]
  return np.packbits(u[:len(u)//8*8]).tobytes()

def elige(r,esperado):
  """(estado, bytes) del bloque; esperado = longitud anunciada por la cabecera.

  Una cabecera desplazada un bit conserva el XOR: entre las posibles se elige la
  que tiene mas caracteres legibles en el nombre, y se exigen al menos 8 de 10."""
  cab=set();datos=Counter()
  for c,n in r['cands']:
    for k in range(-2,3):
      if esperado:
        by=desplaza(c,k)[:esperado]
        if len(by)==esperado and by[0]==255: datos[by]+=n
      if r['dur']<1:
        by=desplaza(c[:26],k)[:19]
        if len(by)==19 and by[0]==0 and by[1]<=3 and any(by) and xor(by)==0 and sum(32<=q<127 for q in by[2:12])>=8: cab.add(by)
  pasan=[q for q in datos if xor(q)==0]
  if pasan:
    mejor=max(pasan,key=lambda q:datos[q])
    # entre todos 0 y todos 1, en segundos reales, con margen del 5 % y 0,2 s
    cuadra=.95*esperado*8*2*243.3e-6<=r['dur']*1.0<=1.05*esperado*8*2*488.6e-6+.2
    fiable=len(pasan)==1 and datos[mejor]==max(datos.values()) and cuadra and r['cor']>=.8
    return ('OK' if fiable else 'DEBIL'),mejor
  if len(cab)==1: return ('OK' if r['cor']>=.6 else 'DEBIL'),cab.pop()
  if len(cab)>1: return 'DEBIL',max(cab,key=lambda q:sum(32<=c<127 for c in q[2:12]))
  if not esperado:
    for by,_ in r['cands']:
      for k in (0,1):
        if len(by)-k>19 and by[0]==255 and xor(by[:len(by)-k])==0: return 'DEBIL',by[:len(by)-k]
  return 'MAL',r['cands'][0][0]

def main():
  ap=argparse.ArgumentParser(description=__doc__,formatter_class=argparse.RawDescriptionHelpFormatter)
  ap.add_argument('wav');ap.add_argument('--desde',type=float,default=0.);ap.add_argument('--hasta',type=float)
  ap.add_argument('--guarda',help='guarda los bloques y candidatos (pickle)')
  a=ap.parse_args();prepara(a.wav,a.desde,a.hasta)
  os.environ.setdefault('OMP_NUM_THREADS','1')
  with Pool(max(1,(os.cpu_count() or 2)-1)) as po: R=list(po.imap(job,list(enumerate(pil)),chunksize=1))
  if a.guarda:
    with open(a.guarda,'wb') as g: pickle.dump(R,g)
  esperado=None
  for r in R:
    t=r['t']+a.desde;pre='%02d:%04.1f'%(t//60,t%60)
    if not r.get('cands'): print(pre,'SIN DATOS');esperado=None;continue
    est,by=elige(r,esperado)
    print(pre,est,'flag %02x, %d bytes%s'%(by[0],len(by),', anunciados %d'%esperado if esperado else ''),'calidad %.3f, %.2f s'%(r['cor'],r['dur']),end='')
    esperado=None
    if est=='OK' and by[0]==0:
      n=by[12]+256*by[13];esperado=n+2
      print(' tipo %d "%s", %d bytes, parametro %d'%(by[1],by[2:12].decode('latin-1').rstrip(),n,by[14]+256*by[15]),end='')
    print()

if __name__=='__main__': main()
