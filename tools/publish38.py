#!/usr/bin/env python3
"""Prepare the exact approved Sillage 3.8 release; never rebuild firmware."""
from pathlib import Path
import base64,hashlib,json,os,re,shutil,subprocess,tempfile,zipfile,io,sys
ROOT=Path(os.environ.get('SILLAGE_PUBLISH_ROOT',Path.cwd())).resolve();REL=ROOT/'releases/v3.8.0'
meta=json.loads((REL/'manifest.json').read_text(encoding='utf-8'));sha=lambda b:hashlib.sha256(b).hexdigest()
raw=base64.b64decode(''.join((REL/'transport'/p).read_text(encoding='ascii') for p in meta['parts']),validate=True)
assert sha(raw)==meta['validated_zip_sha256']
tmp=Path(tempfile.mkdtemp(prefix='sillage38-',dir=os.environ.get('RUNNER_TEMP')))
with zipfile.ZipFile(io.BytesIO(raw)) as z:
 assert z.testzip() is None
 for n in z.namelist():assert (tmp/n).resolve().is_relative_to(tmp.resolve()),n
 z.extractall(tmp)
pack=next(p for p in tmp.iterdir() if p.is_dir());fw=(pack/'Sillage-3.8.fwsc').read_bytes();assert sha(fw)==meta['firmware_sha256']
identity=''.join(chr((fw[i*0x30+0x2f]-i-1)&255) for i in range(20) if fw[i*0x30+0x2f]!=0x7d);assert identity==meta['identity']
with zipfile.ZipFile(pack/'Sources Sillage 3.8.zip') as z:
 for n,expected in meta['source_sha256'].items():
  data=z.read(n);assert sha(data)==expected,n
  p=ROOT/n;assert p.resolve().is_relative_to(ROOT);p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(data)
meta['source_sha256_lf']={n:sha((ROOT/n).read_bytes().replace(b'\r\n',b'\n')) for n in meta['source_sha256']}
for p in (ROOT/'build/gen').glob('*.h'):
 target=ROOT/'generated'/p.name;target.parent.mkdir(exist_ok=True);shutil.copyfile(p,target)
docs=ROOT/'docs';docs.mkdir(exist_ok=True);shutil.copytree(pack/'Web',docs,dirs_exist_ok=True)
shutil.copyfile(pack/'Installer Sillage 3.8.html',docs/'installer.html')
p=docs/'installer.html';s=p.read_text(encoding='utf-8');s=s.replace('Local package. Open Ouvrir Sillage 3.8.html for the editor and guides. Back up your data before installing.','<a href="index.html">Sillage 3.8</a> · <a href="editor.html">Web editor</a> · <a href="manual-3.8.md">Manual</a>. Back up your data before installing.');p.write_text(s,encoding='utf-8')
assert base64.b64decode(re.search(r'const payload="([^"]+)"',s)[1])==fw
assert re.search(r'const expected="([^"]+)"',s)[1]==meta['firmware_sha256'];assert re.search(r'const product="([^"]+)"',s)[1]==meta['identity']
for src,dest in [('Manuel complet 3.8 FR.md','manual-3.8.md'),('Manuel complet 3.8 FR.pdf','Sillage-3.8-Manual-FR.pdf'),('Quick Start 3.8 EN.pdf','Sillage-3.8-Quick-Start-EN.pdf'),('Quick Start 3.8 EN.md','quick-start-3.8.md')]:shutil.copyfile(pack/'Documentation'/src,docs/dest)
reset_en='\n\n## Final 3.8: LIVE JAM RESET ALL\n\nLong-press GLO to open LIVE JAM. ALGORITHM selects the track, K1-K3 shape its sound and K4 adjusts volume. OCT- restores the three Live Jam sound controls of all eight tracks to their values when entering the page. Volumes, notes, mutes and solos are preserved. Replaced presets/engines are protected from incompatible resets. Mutes, solos and RESET ALL remain immediate; no additional Live Jam quantization is included.\n'
reset_fr='\n\n## Version finale 3.8 : RESET ALL dans LIVE JAM\n\nGLO maintenu ouvre LIVE JAM. ALGORITHM choisit la piste, K1-K3 sculptent le son et K4 regle son volume. OCT- restaure les trois commandes sonores Live Jam des huit pistes a leurs valeurs d\u2019entree. Volumes, notes, mutes et solos sont conserves. Un preset/moteur remplace est protege d\u2019une restauration incompatible. Mutes, solos et RESET ALL restent immediats : pas de quantisation Live Jam ajoutee.\n'
for n,add in [('manual-3.8.md',reset_fr),('quick-start-3.8.md',reset_en)]:
 p=docs/n;body=p.read_text(encoding='utf-8');body=body.replace('OCT− ne déclenche plus de retour UNDO dans cette couche.','OCT− restaure les trois commandes sonores Live Jam des huit pistes, sauf les volumes.').replace('OCT− ne fait plus UNDO dans LIVE JAM.','OCT− restaure les trois commandes sonores Live Jam des huit pistes, sans modifier les volumes.');p.write_text(body+add,encoding='utf-8')
shutil.copyfile(docs/'manual-3.8.md',ROOT/'Manuel-de-reference.md');shutil.copyfile(docs/'quick-start-3.8.md',ROOT/'Prise-en-main.md')
for src,dest in [('manual-3.8.md','manual-v3.md'),('Sillage-3.8-Quick-Start-EN.pdf','Sillage-V3-Quick-Start-EN.pdf')]:shutil.copyfile(docs/src,docs/dest)
shutil.copyfile(pack/'Documentation/RESET ALL - ajout final 3.8.txt',docs/'LIVE-JAM-RESET-ALL.txt')
(ROOT/'downloads').mkdir(exist_ok=True);(ROOT/'downloads/Sillage.fwsc').write_bytes(fw)
public=json.loads((REL/'public-texts.json').read_text(encoding='utf-8'))
for n,text in public.items():
 p=ROOT/n;assert p.resolve().is_relative_to(ROOT);p.parent.mkdir(parents=True,exist_ok=True);p.write_text(text,encoding='utf-8')
binaries=REL/'public-binary.json'
if binaries.exists():
 for n,encoded in json.loads(binaries.read_text(encoding='utf-8')).items():
  p=ROOT/n;assert p.resolve().is_relative_to(ROOT);p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(base64.b64decode(encoded,validate=True))
 shutil.copyfile(docs/'Sillage-3.8-Quick-Start-EN.pdf',docs/'Sillage-V3-Quick-Start-EN.pdf')
shutil.copytree(pack/'Verifications',REL/'tests',dirs_exist_ok=True)
meta['public_upload']=True;(REL/'manifest.json').write_text(json.dumps(meta,indent=2)+'\n',encoding='utf-8')
verify="""from pathlib import Path
import json,hashlib,base64,re
r=Path(__file__).resolve().parents[1];m=json.loads((r/'releases/v3.8.0/manifest.json').read_text());h=lambda b:hashlib.sha256(b).hexdigest();fw=(r/'downloads/Sillage.fwsc').read_bytes();assert h(fw)==m['firmware_sha256']
for n,v in m['source_sha256_lf'].items():assert h((r/n).read_bytes().replace(b'\\r\\n',b'\\n'))==v,n
s=(r/'docs/installer.html').read_text();assert base64.b64decode(re.search(r'const payload="([^"]+)"',s)[1])==fw
print('PASS: approved 3.8 firmware, source inputs and installer match')
"""
(ROOT/'tools/verify_release_38.py').write_text(verify,encoding='utf-8')
subprocess.run([sys.executable,str(ROOT/'tools/verify_release_38.py')],check=True,cwd=ROOT)
dist=ROOT/'dist/release-3.8';dist.mkdir(parents=True,exist_ok=True)
(dist/'Sillage.fwsc').write_bytes(fw);(dist/'Sillage-3.8.zip').write_bytes(raw)
shutil.copyfile(pack/'Sources Sillage 3.8.zip',dist/'Sillage-3.8-sources.zip');shutil.copyfile(docs/'Sillage-3.8-Quick-Start-EN.pdf',dist/'Sillage-3.8-Quick-Start-EN.pdf')
(dist/'SHA256SUMS.txt').write_text(''.join(sha(p.read_bytes())+'  '+p.name+'\n' for p in sorted(dist.iterdir()) if p.is_file() and p.name!='SHA256SUMS.txt'),encoding='ascii')
assert sha((dist/'Sillage-3.8.zip').read_bytes())==meta['validated_zip_sha256']
paths=list(meta['source_sha256'])+['generated','docs','downloads/Sillage.fwsc','fmhub.json','README.md','BUILDING.md','recompiler-fm1.sh','MISE-EN-LIGNE-GITHUB.md','Manuel-de-reference.md','Prise-en-main.md','releases/v3.8.0/manifest.json','releases/v3.8.0/tests','tools/verify_release_38.py','RELEASE_NOTES_3.8.md']
if '--stage' in sys.argv:subprocess.run(['git','add','-f','--']+paths,check=True,cwd=ROOT)
print('Prepared exact validated 3.8 release and public pages')
