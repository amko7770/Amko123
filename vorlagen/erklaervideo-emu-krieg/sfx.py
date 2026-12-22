import numpy as np,wave
sr=48000;N=int(62.4*sr);a=np.zeros(N);rng=np.random.default_rng(1)
def add(t,x):
    i=int(max(0,t)*sr);x=x[:N-i];a[i:i+len(x)]+=x
def whoosh(t):
    n=int(.35*sr);x=np.convolve(rng.normal(size=n),np.ones(24)/24,'same');add(t-.17,x*np.sin(np.linspace(0,np.pi,n))**2*.35)
def popp(t,f=520):
    u=np.arange(int(.12*sr))/sr;add(t,.22*np.sin(2*np.pi*(f*u+900*u*u))*np.exp(-u*38))

def bell(t,f=2100,v=.07):
    u=np.arange(int(.5*sr))/sr;add(t,v*(np.sin(2*np.pi*f*u)+.6*np.sin(2*np.pi*f*1.51*u))*np.exp(-u*11))
def boom(t,v=.5):
    u=np.arange(int(.25*sr))/sr;add(t,v*np.sin(2*np.pi*(90*u-90*u*u))*np.exp(-u*18))
def crack(t):
    n=int(.6*sr);add(t,rng.normal(size=n)*np.exp(-np.arange(n)/sr*9)*.09);boom(t,.25)
def boom(t,v=.5):
    u=np.arange(int(.25*sr))/sr;add(t,v*np.sin(2*np.pi*(90*u-90*u*u))*np.exp(-u*18))
def crack(t):
    n=int(.6*sr);add(t,rng.normal(size=n)*np.exp(-np.arange(n)/sr*9)*.09);boom(t,.25)
def boom(t,v=.5):
    u=np.arange(int(.25*sr))/sr;add(t,v*np.sin(2*np.pi*(90*u-90*u*u))*np.exp(-u*18))
def crack(t):
    n=int(.6*sr);add(t,rng.normal(size=n)*np.exp(-np.arange(n)/sr*9)*.09);boom(t,.25)
def boom(t,v=.5):
    u=np.arange(int(.25*sr))/sr;add(t,v*np.sin(2*np.pi*(90*u-90*u*u))*np.exp(-u*18))
def crack(t):
    n=int(.6*sr);add(t,rng.normal(size=n)*np.exp(-np.arange(n)/sr*9)*.09);boom(t,.25)
for t in [6.4, 8.48, 10.56, 15.36, 18.96, 23.76, 29.12, 32.64, 36.16, 37.92, 43.52, 45.84, 51.04, 53.6, 57.28, 44.8, 47.36, 55.92]:whoosh(t)
for t in [3.96, 5.08, 12.32, 19.92, 25.76, 26.24, 27.6, 54.72, 59.04, 59.84]:popp(t,520)
for t in [7.6, 9.44, 31.44, 44.8, 56.32]:boom(t)
for s0,n in [(5.58,6),(40.56,9),(46.6,6)]:
    for i in range(n):
        m=int(.07*sr);add(s0+i*.09,rng.normal(size=m)*np.exp(-np.arange(m)/sr*70)*.13)
for i in range(3):bell(36.4+i*.16,900,.09)
for i in range(4):boom(40.56+i*.35,.3)
w=wave.open('sfx.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes((np.clip(a,-1,1)*32767).astype('<i2').tobytes())
