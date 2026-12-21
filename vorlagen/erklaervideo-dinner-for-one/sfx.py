import numpy as np,wave
sr=48000;N=int(68.4*sr);a=np.zeros(N);rng=np.random.default_rng(1)
def add(t,x):
    i=int(max(0,t)*sr);x=x[:N-i];a[i:i+len(x)]+=x
def whoosh(t):
    n=int(.35*sr);x=np.convolve(rng.normal(size=n),np.ones(24)/24,'same');add(t-.17,x*np.sin(np.linspace(0,np.pi,n))**2*.35)
def popp(t,f=520):
    u=np.arange(int(.12*sr))/sr;add(t,.22*np.sin(2*np.pi*(f*u+900*u*u))*np.exp(-u*38))

def bell(t,f=2100,v=.07):
    u=np.arange(int(.5*sr))/sr;add(t,v*(np.sin(2*np.pi*f*u)+.6*np.sin(2*np.pi*f*1.51*u))*np.exp(-u*11))
for t in [3.42, 5.4, 6.92, 11.62, 15.15, 18.24, 20.66, 23.64, 25.1, 28.2, 31.56, 36.88, 38.0, 40.28, 46.5, 51.18, 56.1, 58.2, 62.78, 64.72]:whoosh(t)
def boom(t,v=.5):
    u=np.arange(int(.25*sr))/sr;add(t,v*np.sin(2*np.pi*(90*u-90*u*u))*np.exp(-u*18))
def crack(t):
    n=int(.6*sr);add(t,rng.normal(size=n)*np.exp(-np.arange(n)/sr*9)*.09);boom(t,.25)
for i in range(16):bell(23.69+i*.045,1500+i*70,.05)
for i in range(11):popp(25.4+i*.17,300+i*20)
for i in range(4):popp(18.39+i*.14,420-i*40)
for t in [3.97,17.05,32.06,35.2,40.58,51.78,54.38]:popp(t,520)
for i in range(5):crack(38+i*.38);crack(64.7+i*.4)
boom(60.75)
for t in [65.1,66]:bell(t,2300,.1)
w=wave.open('sfx.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes((np.clip(a,-1,1)*32767).astype('<i2').tobytes())
