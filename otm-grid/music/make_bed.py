# Generates otm-bed-slow-dark. Run `python3 make_bed.py` (writes bed.wav), then:
# ffmpeg -i bed.wav -af loudnorm=I=-20:TP=-1.5:LRA=11 -c:a libmp3lame -b:a 192k otm-bed-slow-dark.mp3
# Pure numpy synthesis: sines, filtered noise, FFT reverb. No samples or recordings are used.
import numpy as np, wave
from numpy.fft import rfft, irfft
sr=44100; bpm=59; beat=60/bpm; bar=beat*4; nbars=12; T=bar*nbars
n_all=int(sr*T); t=np.arange(n_all)/sr; rng=np.random.default_rng(28)
def fft_lp(x,fc,order=2):
    X=rfft(x); f=np.fft.rfftfreq(len(x),1/sr); X/= (1+(f/fc)**(2*order))**.5; return irfft(X,len(x))
mid=lambda n:440*2**((n-69)/12)
chords=[[57,60,64],[53,57,60],[48,55,60],[52,55,59]]; roots=[45,41,36,40]
seg=bar*3; ov=2.0
pad=np.zeros(n_all); sub=np.zeros(n_all)
for ci in range(4):
    s=max(0,int((ci*seg-ov)*sr)); e=min(n_all,int(((ci+1)*seg+ov)*sr)); n=e-s; tt=np.arange(n)/sr
    # raised-cosine window that overlaps the neighbours, so chords crossfade with no gap
    w=np.ones(n); A=int(2*ov*sr)
    if ci>0: w[:A]=0.5-0.5*np.cos(np.linspace(0,np.pi,A))
    if ci<3: w[-A:]=0.5+0.5*np.cos(np.linspace(0,np.pi,A))
    for note in chords[ci]:
        for det in (-0.1,0,0.1):
            f=mid(note)*2**(det/12); ph=rng.random()*6.28
            pad[s:e]+=sum(np.sin(2*np.pi*f*k*tt+ph)/k**1.3 for k in range(1,7))*w*0.03
    sub[s:e]+=np.sin(2*np.pi*mid(roots[ci]-12)*tt)*w*0.28
sweep=0.5+0.5*np.sin(2*np.pi*t/seg-np.pi/2)
padf=fft_lp(pad,450)*(1-0.45*sweep)+fft_lp(pad,1500)*(0.45*sweep)
# soft kick: sine with a falling pitch, no click
kl=int(0.55*sr); kt=np.arange(kl)/sr; f=44+60*np.exp(-kt*28); kick=np.sin(2*np.pi*np.cumsum(f)/sr)*np.exp(-kt*6.5); kick[:64]*=np.linspace(0,1,64); kick*=0.5
nl=int(0.7*sr); nt=np.arange(nl)/sr; sn=fft_lp(rng.standard_normal(nl),1400)*np.exp(-nt*4.5); sn[:400]*=np.linspace(0,1,400); sn*=0.10/np.abs(sn).max()*3
drums=np.zeros(n_all)
for b in range(int(T/beat)):
    if b<4 or b>=int(T/beat)-4: continue
    i=int(b*beat*sr)
    if b%4==0: drums[i:i+kl]+=kick[:max(0,min(kl,n_all-i))]
    if b%4==2: drums[i:i+nl]+=sn[:max(0,min(nl,n_all-i))]
air=fft_lp(rng.standard_normal(n_all),800)*0.025*(0.6+0.4*np.sin(2*np.pi*t/17))
mix=padf+sub+drums+air
irl=int(3.4*sr); ir=rng.standard_normal(irl)*np.exp(-np.arange(irl)/sr*1.5); ir=fft_lp(ir,3000); ir/=np.abs(ir).sum()/6
N=1<<(n_all+irl-1).bit_length(); wet=irfft(rfft(mix,N)*rfft(ir,N),N)[:n_all]
out=0.62*mix+0.5*wet
d=int(0.012*sr); st=np.stack([out,np.concatenate([np.zeros(d),out[:-d]])],1)
fi=np.ones(n_all); fi[:int(3*sr)]=np.linspace(0,1,int(3*sr)); fi[-int(4*sr):]=np.linspace(1,0,int(4*sr)); st*=fi[:,None]
st/=np.abs(st).max()/0.89
w=wave.open('bed.wav','wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(sr); w.writeframes((st*32767).astype(np.int16).tobytes()); w.close()
