from pathlib import Path
import re
OLD_IDS=[2, 3, 7, 8, 11, 13, 14, 17, 18, 20, 22, 23, 26, 27, 29, 30]
def compact(path):
 p=Path(path);s=p.read_text();
 if 'static const uint8_t SMP_PRESET_ORIG' in s:return 0
 m=re.search(r'static const uint8_t SMP_DATA\[(\d+)\] = \{(.*?)\n\};',s,re.S);assert m
 data=bytes(map(int,re.findall(r'\d+',m[2])));assert len(data)==int(m[1])
 z=re.search(r'static const smp_zone_t SMP_ZONES\[\] = \{(.*?)\n\};',s,re.S);assert z
 rows=[list(map(int,re.findall(r'-?\d+',x))) for x in re.findall(r'\{([^{}]+)\}',z[1])]
 if len(rows)>=11 and rows[5][0]!=rows[0][0]:
  lo=rows[5][0];hi=rows[10][0]+((rows[10][1]+3)//4)*2
  assert (lo,hi)==(24810,51798),(lo,hi)
  trimmed=data[:lo]+data[hi:];delta=hi-lo
  for j,row in enumerate(rows):
   if 5<=j<=10:rows[j]=rows[0].copy()
   elif row[0]>=hi:row[0]-=delta
  body='\n'.join('    '+','.join(map(str,trimmed[i:i+32]))+',' for i in range(0,len(trimmed),32))
  s=s[:m.start()]+f'static const uint8_t SMP_DATA[{len(trimmed)}] = {{\n'+body+'\n};'+s[m.end():]
  z=re.search(r'static const smp_zone_t SMP_ZONES\[\] = \{(.*?)\n\};',s,re.S)
  s=s[:z.start(1)]+'\n'+''.join('    {'+', '.join(map(str,row))+'},\n' for row in rows)+s[z.end(1):]
  def offset(mm):
   val=int(mm[2]);return mm[1]+str(val-delta if val>=hi else val)
  s=re.sub(r'(#define SLC_(?:BREAK|FUNK|PIANO)_INIT \{[^\n]*?\{\{)(\d+)',offset,s)
  assert trimmed[:lo]==data[:lo] and trimmed[lo:]==data[hi:]
 else:delta=0
 s=s.replace('{"FLUTE", 5, 3}','{"PIANO", 0, 5}').replace('{"SAX", 8, 3}','{"PIANO", 0, 5}')
 # Keep factory IDs stable, hide retired entries and append replacements in ANALOG.
 a=s.index('static const preset_t SMP_PRESET_TABLE[]');b=s.index('\n};',a)
 chunk=s[a:b];chunk=chunk.replace('#include "sillage_sample_presets.inc"',(next(base for base in p.parents if (base/'firmware/src').is_dir())/'firmware/src/sillage_sample_presets.inc').read_text())
 entries=re.findall(r'^\s*\{.*$',chunk,re.M);assert len(entries)==31,len(entries)
 piano='    {"PIANO", {0, 0, 0, 1, 127, 0, 0, 0}, {0, 127, 127, 70}, 0, 0, TAG(PT_KEYS)},'
 for i in OLD_IDS:entries[i]=piano
 s=s[:a]+'static const preset_t SMP_PRESET_TABLE[] = {\n'+'\n'.join(x.strip() for x in entries)+s[b:]
 s=s.replace('SMP_SET_ORIG[] = {0, 0, 2, 3, 0}','SMP_SET_ORIG[] = {0, 0, 0, 0, 0}').replace('#define SMP_NALIAS 2','#define SMP_NALIAS 18')
 s=s.replace('"FLUTE"','"PIANO"').replace('"SAX"','"PIANO"')
 aliases=[0 if i in OLD_IDS or i in (1,4) else i for i in range(31)]
 s+='\nstatic const uint8_t SMP_PRESET_ORIG[31]={'+','.join(map(str,aliases))+'};\n'
 p.write_text(s,encoding='utf-8');return delta
if __name__=='__main__':
 import sys
 print('Sample bytes removed:',compact(sys.argv[1]))
