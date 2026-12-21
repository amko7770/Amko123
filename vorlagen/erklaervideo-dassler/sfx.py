import numpy as np,wave
sr=48000;N=int(65.6*sr);a=np.zeros(N);rng=np.random.default_rng(1)
def add(t,x):
    i=int(max(0,t)*sr);x=x[:N-i];a[i:i+len(x)]+=x
def whoosh(t):
    n=int(.35*sr);x=np.convolve(rng.normal(size=n),np.ones(24)/24,'same');add(t-.17,x*np.sin(np.linspace(0,np.pi,n))**2*.35)
def popp(t,f=520):
    u=np.arange(int(.12*sr))/sr;add(t,.22*np.sin(2*np.pi*(f*u+900*u*u))*np.exp(-u*38))

def bell(t,f=2100,v=.07):
    u=np.arange(int(.5*sr))/sr;add(t,v*(np.sin(2*np.pi*f*u)+.6*np.sin(2*np.pi*f*1.51*u))*np.exp(-u*11))
for t in [1.8, 7.05, 10.55, 14.45, 19.15, 21.2, 23.2, 26.75, 31.2, 36.0, 39.85, 43.95, 50.15, 55.65, 60.85, 3.2, 42.2, 53.45, 58.65]:whoosh(t)
def boom(t,v=.5):
    u=np.arange(int(.25*sr))/sr;add(t,v*np.sin(2*np.pi*(90*u-90*u*u))*np.exp(-u*18))
def crack(t):
    n=int(.6*sr);add(t,rng.normal(size=n)*np.exp(-np.arange(n)/sr*9)*.09);boom(t,.25)
for t in [.3,4.75,21.5,28.3,43.1,58.75]:boom(t)
for t in [7.8,33.7,34.2,35.1,37.7,38.2,39,46.35,48.55,56.7,61.6,63.05]:popp(t,520)
for i in range(4):bell(19.3+i*.2,1500+i*200,.08)
for i in range(3):crack(19.4+i*.45);crack(42.4+i*.4)
w=wave.open('sfx.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes((np.clip(a,-1,1)*32767).astype('<i2').tobytes())
