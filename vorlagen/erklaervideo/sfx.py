import numpy as np,wave
sr=48000;N=int(36.6*sr);a=np.zeros(N);rng=np.random.default_rng(1)
def add(t,x):
    i=int(max(0,t)*sr);x=x[:N-i];a[i:i+len(x)]+=x
def whoosh(t):
    n=int(.35*sr);x=np.convolve(rng.normal(size=n),np.ones(24)/24,'same');add(t-.17,x*np.sin(np.linspace(0,np.pi,n))**2*.35)
def popp(t,f=520):
    u=np.arange(int(.12*sr))/sr;add(t,.22*np.sin(2*np.pi*(f*u+900*u*u))*np.exp(-u*38))
for t in [2.78,5.28,12.6,16.32,20.12,23.88,29.24,32.36]:whoosh(t)
for t,f in [(.5,500),(.62,560),(.74,620),(.86,680),(7.44,520),(9.28,620),(10.96,740),(17.07,420),(18.27,520),(24.28,480)]:popp(t,f)
for i in range(12):popp(29.49+i*.07,480+i*35)
for i in range(9):popp(33.26+i*.13,520+i*45)
w=wave.open('sfx.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes((np.clip(a,-1,1)*32767).astype('<i2').tobytes())
