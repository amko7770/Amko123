import numpy as np,wave
sr=48000;N=int(68.8*sr);a=np.zeros(N);rng=np.random.default_rng(1)
def add(t,x):
    i=int(max(0,t)*sr);x=x[:N-i];a[i:i+len(x)]+=x
def whoosh(t):
    n=int(.35*sr);x=np.convolve(rng.normal(size=n),np.ones(24)/24,'same');add(t-.17,x*np.sin(np.linspace(0,np.pi,n))**2*.35)
def popp(t,f=520):
    u=np.arange(int(.12*sr))/sr;add(t,.22*np.sin(2*np.pi*(f*u+900*u*u))*np.exp(-u*38))

def bell(t,f=2100,v=.07):
    u=np.arange(int(.5*sr))/sr;add(t,v*(np.sin(2*np.pi*f*u)+.6*np.sin(2*np.pi*f*1.51*u))*np.exp(-u*11))
for t in [2.65, 4.45, 6.15, 10.25, 16.4, 21.85, 23.6, 25.05, 28.15, 30.5, 36.85, 40.65, 45.15, 47.65, 49.65, 51.75, 55.5, 59.05, 61.65, 65.2]:whoosh(t)
for i in range(6):bell(.1+i*.2,2100+(i%2)*260)
for i in range(6):bell(65.3+i*.2,2100+(i%2)*260)
for i in range(9):popp(2.75+i*.06,460+i*30)
for t in [8.25,25.35,26.45,34.5,35.1,36,38.35,53.5,50.35,62.35,65.5]:popp(t,540)
for i in range(9):popp(52.1+i*.13,430+i*25)
for t in [5.15,5.3,60.8]:
    u=np.arange(int(.25*sr))/sr;add(t,.5*np.sin(2*np.pi*(90*u-90*u*u))*np.exp(-u*18))
w=wave.open('sfx.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes((np.clip(a,-1,1)*32767).astype('<i2').tobytes())
