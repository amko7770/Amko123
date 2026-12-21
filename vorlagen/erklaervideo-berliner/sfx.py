import numpy as np,wave
sr=48000;N=int(67.2*sr);a=np.zeros(N);rng=np.random.default_rng(1)
def add(t,x):
    i=int(max(0,t)*sr);x=x[:N-i];a[i:i+len(x)]+=x
def whoosh(t):
    n=int(.35*sr);x=np.convolve(rng.normal(size=n),np.ones(24)/24,'same');add(t-.17,x*np.sin(np.linspace(0,np.pi,n))**2*.35)
def popp(t,f=520):
    u=np.arange(int(.12*sr))/sr;add(t,.22*np.sin(2*np.pi*(f*u+900*u*u))*np.exp(-u*38))

def bell(t,f=2100,v=.07):
    u=np.arange(int(.5*sr))/sr;add(t,v*(np.sin(2*np.pi*f*u)+.6*np.sin(2*np.pi*f*1.51*u))*np.exp(-u*11))
for t in [3.85, 8.7, 11.05, 14.05, 15.55, 20.15, 24.45, 26.85, 29.85, 41.7, 45.25, 47.35, 50.65, 54.75, 57.75, 60.55, 64.15]:whoosh(t)
def boom(t,v=.5):
    u=np.arange(int(.25*sr))/sr;add(t,v*np.sin(2*np.pi*(90*u-90*u*u))*np.exp(-u*18))
def crack(t):
    n=int(.6*sr);add(t,rng.normal(size=n)*np.exp(-np.arange(n)/sr*9)*.09);boom(t,.25)
for t in [1.95,3.02,18.6,19,27.65,59.52]:boom(t)
for t in [5.8,6.4,7.2,12.65,22.75,25.8,33.8,36.15,38.95,45.75,58.15,64.75]:popp(t,520)
for i in range(4):popp(60.95+i*.22,440+i*80)
for i in range(5):boom(51.05+i*.75,.4)
for i in range(4):crack(41.75+i*.38)
for i in range(6):bell(41.8+i*.12,1700+i*140,.06)
w=wave.open('sfx.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes((np.clip(a,-1,1)*32767).astype('<i2').tobytes())
