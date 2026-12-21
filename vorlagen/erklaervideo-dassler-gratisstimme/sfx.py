import numpy as np,wave
sr=48000;N=int(57.333*sr);a=np.zeros(N);rng=np.random.default_rng(1)
def add(t,x):
    i=int(max(0,t)*sr);x=x[:N-i];a[i:i+len(x)]+=x
def whoosh(t):
    n=int(.35*sr);x=np.convolve(rng.normal(size=n),np.ones(24)/24,'same');add(t-.17,x*np.sin(np.linspace(0,np.pi,n))**2*.35)
def popp(t,f=520):
    u=np.arange(int(.12*sr))/sr;add(t,.22*np.sin(2*np.pi*(f*u+900*u*u))*np.exp(-u*38))

def bell(t,f=2100,v=.07):
    u=np.arange(int(.5*sr))/sr;add(t,v*(np.sin(2*np.pi*f*u)+.6*np.sin(2*np.pi*f*1.51*u))*np.exp(-u*11))
for t in [1.4, 4.96, 7.3, 10.98, 15.38, 16.79, 18.48, 22.09, 25.55, 29.92, 33.79, 38.07, 43.33, 48.6, 52.84, 2.28, 36.66, 46.61, 51.73]:whoosh(t)
def boom(t,v=.5):
    u=np.arange(int(.25*sr))/sr;add(t,v*np.sin(2*np.pi*(90*u-90*u*u))*np.exp(-u*18))
def crack(t):
    n=int(.6*sr);add(t,rng.normal(size=n)*np.exp(-np.arange(n)/sr*9)*.09);boom(t,.25)
for t in [0.22, 3.39, 17.01, 23.07, 37.44, 51.79]:boom(t)
for t in [5.35, 28.8, 29.17, 29.55, 31.45, 32.02, 32.88, 39.95, 42.03, 49.62, 54.09, 55.24]:popp(t,520)
for i in range(4):bell(15.48+i*.2,1500+i*200,.08)
for i in range(3):crack(15.55+i*.45);crack(36.87+i*.4)
w=wave.open('sfx.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes((np.clip(a,-1,1)*32767).astype('<i2').tobytes())
