import json,sys,numpy as np,wave
SR=44100;D=json.load(open('timing.json'));C=json.loads(open('cuts.json').read());v=np.load('voice.npy');x=np.zeros(len(v)+SR,'f4');R=np.random.default_rng(3)
def put(t,a,g):
    s=max(0,int(t*SR));a=a[:len(x)-s];x[s:s+len(a)]+=a*g
T=lambda d:np.arange(int(d*SR))/SR
def bp(n,lo,hi):
    f=np.fft.rfft(R.standard_normal(n));q=np.fft.rfftfreq(n,1/SR);f*=np.exp(-((np.log(q+1)-np.log((lo*hi)**.5))/np.log((hi/lo)**.5))**2);a=np.fft.irfft(f,n);return a/np.abs(a).max()
def whoosh(d=.28):t=T(d);return bp(len(t),500,5000)*np.sin(np.pi*t/d)**2
def boom():t=T(.8);return np.sin(2*np.pi*(45*t+14*(1-np.exp(-t*12))))*np.exp(-t*6)+.5*bp(len(t),80,900)*np.exp(-t*14)
def crunch():
    a=np.zeros(int(.4*SR))
    for k in range(9):
        n=int(.03*SR);s=int((k*.032+R.random()*.015)*SR);a[s:s+n]+=bp(n,1200,7000)*np.exp(-np.arange(n)/n*5)*(1-k*.08)
    return a
def pop(f=500):t=T(.12);return np.sin(2*np.pi*(f*t+f*3*t*t))*np.exp(-t*30)
def ding(f=1320):t=T(1.0);return (np.sin(2*np.pi*f*t)+.5*np.sin(2*np.pi*f*2.01*t))*np.exp(-t*5)
def buzz():t=T(.4);return np.sign(np.sin(2*np.pi*130*t))*np.exp(-t*4)*.5
def scratch():t=T(.25);return bp(len(t),900,3500)*np.abs(np.sin(2*np.pi*14*t))
L=D['L'];W=D['W']
def w(s,a=0):return next(q[1] for q in W if s in q[0].lower() and q[1]>=a)
for c in C[1:]:put(c-.12,whoosh(),.10)
put(.23,boom(),.5);b=w('reinbei')+.12;put(b,crunch(),.4)
put(L[2][0]+.5,crunch(),.28);put(L[4][0]+.75,crunch(),.2);put(L[6][0]+1.05,crunch(),.24)
for i in(3,5,7):put(L[i][1]+.02,pop(320),.25)
o=C[9];put(C[8]+.9,boom(),.35);put(C[8]+.9,buzz(),.12)
for k in range(5):put(o+k*np.pi/7+.1,boom()[:int(.2*SR)],.28)
s=L[9][1]
for k in range(3):put(s+.25+k*.3,pop(1500),.14)   # Ticken in der Stille
put(L[10][0],pop(420),.3);put(L[11][0],ding(1046),.12);put(L[11][0]+.35,pop(600),.22)
put(L[12][0],ding(1318),.1);put(L[13][0],pop(500),.25);put(L[13][1],ding(1568),.14)
m=v*2.2+x[:len(v)];m=np.tanh(m*.9);m*=.85/np.abs(m).max()
f=wave.open('mix.wav','wb');f.setparams((1,2,SR,0,'NONE',''));f.writeframes((m*32767).astype('<i2').tobytes())
