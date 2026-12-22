# Eigene Hintergrundmusik, komplett berechnet, keine fremden Rechte. python musik.py <sekunden> <ziel.wav>
import numpy as np,wave,sys
sr=48000;D=float(sys.argv[1]);N=int(D*sr);bpm=96;b=60/bpm;r=np.random.default_rng(4);a=np.zeros(N+sr*3)
def put(t,x):
    i=int(t*sr)
    if i<N:a[i:i+len(x)]+=x[:len(a)-i]
def tone(f,d,v,k,h=(1,.35,.12)):
    u=np.arange(int(d*sr))/sr;return v*sum(g*np.sin(2*np.pi*f*(i+1)*u) for i,g in enumerate(h))*np.exp(-u*k)*np.minimum(1,u/.006)
def hz(m):return 440*2**((m-69)/12)
def kick():
    u=np.arange(int(.3*sr))/sr;return .55*np.sin(2*np.pi*(48*u+9*(1-np.exp(-u*30))))*np.exp(-u*11)
def noise(d,k,v):
    n=int(d*sr);x=r.normal(size=n);x=np.diff(x,prepend=0);return v*x*np.exp(-np.arange(n)/sr*k)
CH=[(45,[57,60,64,67]),(41,[57,60,65,69]),(48,[55,60,64,67]),(43,[55,59,62,67])]
bar=0;t=0
while t<D:
    root,ch=CH[bar%4]
    for q,m in [(0,root),(1.5,root),(2,root+12),(3.5,root)]:put(t+q*b,tone(hz(m),.5,.26,5,(1,.5,.2,.1)))
    for q in range(8):put(t+q*b/2,tone(hz(ch[[0,2,1,3,2,1,3,2][q]]+12),.45,.075,8))
    for q in (0,2,2.5):put(t+q*b,kick())
    for q in (1,3):put(t+q*b,noise(.16,26,.09))
    if bar>=2:
        for q in range(8):put(t+(q/2+(.04 if q%2 else 0))*b,noise(.04,95,.035))
    bar+=1;t+=4*b
a=a[:N];a*=np.minimum(1,(N-np.arange(N))/(sr*1.5));a/=abs(a).max()*1.1
w=wave.open(sys.argv[2],'wb');w.setparams((1,2,sr,0,'NONE',''));w.writeframes((a*32767).astype('<i2').tobytes())
