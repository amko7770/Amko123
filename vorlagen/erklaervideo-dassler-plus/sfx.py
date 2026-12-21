import numpy as np,wave
sr=48000;N=int(61.467*sr);a=np.zeros(N);rng=np.random.default_rng(1)
def add(t,x):
    i=int(max(0,t)*sr);x=x[:N-i];a[i:i+len(x)]+=x
def whoosh(t):
    n=int(.35*sr);x=np.convolve(rng.normal(size=n),np.ones(24)/24,'same');add(t-.17,x*np.sin(np.linspace(0,np.pi,n))**2*.35)
def popp(t,f=520):
    u=np.arange(int(.12*sr))/sr;add(t,.22*np.sin(2*np.pi*(f*u+900*u*u))*np.exp(-u*38))

def bell(t,f=2100,v=.07):
    u=np.arange(int(.5*sr))/sr;add(t,v*(np.sin(2*np.pi*f*u)+.6*np.sin(2*np.pi*f*1.51*u))*np.exp(-u*11))
for t in [1.46, 5.25, 7.7, 11.65, 16.3, 17.86, 19.64, 23.19, 27.15, 31.98, 35.97, 40.55, 46.17, 51.82, 56.23, 2.36, 38.92, 49.61, 54.76]:whoosh(t)
def boom(t,v=.5):
    u=np.arange(int(.25*sr))/sr;add(t,v*np.sin(2*np.pi*(90*u-90*u*u))*np.exp(-u*18))
def crack(t):
    n=int(.6*sr);add(t,rng.normal(size=n)*np.exp(-np.arange(n)/sr*9)*.09);boom(t,.25)
for t in [0.26, 3.51, 18.1, 24.46, 39.85, 54.87]:boom(t)
for t in [5.72, 30.58, 31.0, 31.49, 33.57, 34.16, 35.04, 42.53, 44.71, 52.89, 57.69, 58.89]:popp(t,520)
for i in range(4):bell(16.40+i*.2,1500+i*200,.08)
for i in range(3):crack(16.47+i*.45);crack(39.19+i*.4)
w=wave.open('sfx.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes((np.clip(a,-1,1)*32767).astype('<i2').tobytes())
