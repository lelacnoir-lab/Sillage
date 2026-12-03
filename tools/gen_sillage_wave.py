# SPDX-License-Identifier: GPL-3.0-only
from pathlib import Path
import math,json
H=16
# Original spectra, not copies of commercial factory tables.
def reson(center,width):return {h:(.16/h)+(.7*math.exp(-.5*((h-center)/width)**2)) for h in range(1,H+1)}
def vowel(f1,f2,f3):
 return {h:(.25+9*math.exp(-.5*((150*h-f1)/120)**2)+10*math.exp(-.5*((150*h-f2)/180)**2)+3*math.exp(-.5*((150*h-f3)/240)**2))/h for h in range(1,H+1)}
banks={
 'DIGITAL':[{h:math.sin(math.pi*h*.16)/h for h in range(1,H+1)},reson(5,.9),reson(11,1.3),{h:(1/h if h%3 else -.7/h) for h in range(1,H+1)}],
 'VOCAL':[vowel(800,1200,2400),vowel(450,1850,2600),vowel(280,2250,2900),vowel(360,750,2400)],
 'GLASS':[{1:.65,3:.08,5:.35,7:.85,11:.5,16:.25},{1:.65,2:.1,8:.9,13:.65,16:.2},{1:.65,4:.75,9:.75,15:.65},{1:.6,2:.05,6:.6,11:1,14:.4,16:.3}],
 'SPECTRAL':[{h:math.exp(-h/3)/h for h in range(1,H+1)},{h:(1/h if h%2 else .12/h)+.22*math.exp(-.5*((h-9)/1.8)**2) for h in range(1,H+1)},reson(7,2.1),{h:.6/h+.3*math.exp(-.5*((h-13)/2.4)**2) for h in range(1,H+1)}]
}
# Warm bowed-string spectra: subdued low harmonics to brighter saw-like upper partials.
banks['STRINGS']=[{h:math.exp(-h/3.5)/(h**1.25) for h in range(1,H+1)},
 {h:math.exp(-h/7)/(h**1.05)*(1.12 if h%2 else .75) for h in range(1,H+1)},
 {h:math.exp(-h/12)/h*(1+.35*math.exp(-.5*((h-5)/2)**2)) for h in range(1,H+1)},
 {h:math.exp(-h/18)/(h**.95)*(1+.3*math.exp(-.5*((h-9)/2.8)**2)) for h in range(1,H+1)}]
full=[];low=[]
for name,frames in banks.items():
 fb=[];lb=[]
 for hs in frames:
  ys=[sum(a*math.sin(2*math.pi*h*i/256) for h,a in hs.items()) for i in range(256)];scale=15000/max(abs(v) for v in ys)
  fb.append([round(v*scale) for v in ys])
  lb.append([round(sum(a*math.sin(2*math.pi*h*i/64) for h,a in hs.items() if h<=8)*scale) for i in range(64)])
 full.append(fb);low.append(lb)
s='/* SPDX-License-Identifier: GPL-3.0-only */\n/* Original Sillage expressive tables, generated offline. No commercial wave data. */\n#define WT_NBANKS 5u\n#define WT_NFRAMES 4u\nstatic const char *const WT_NAMES[]={"DIGITAL","VOCAL","GLASS","SPECTRAL","STRINGS"};\n'
for symbol,data,points in [('WT_FRAMES',full,256),('WT_LOW_FRAMES',low,64)]:
 s+=f'static const int16_t {symbol}[WT_NBANKS][WT_NFRAMES][{points}]={{\n'
 for name,frames in zip(banks,data):
  s+=' { /* '+name+' */\n'
  for row in frames:s+='  {\n'+''.join('   '+','.join(map(str,row[i:i+16]))+',\n' for i in range(0,len(row),16))+'  },\n'
  s+=' },\n'
 s+='};\n'
(Path(__file__).resolve().parents[1]/'firmware/src/sillage_wt_frames.h').write_text(s)
