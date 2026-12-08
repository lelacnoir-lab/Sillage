#!/usr/bin/env python3
"""Prepare the exact approved Sillage 3.9.1 release; never rebuild firmware."""
from pathlib import Path
import base64,hashlib,json,os,re,shutil,subprocess,tempfile,zipfile,io,sys
ROOT=Path(os.environ.get('SILLAGE_PUBLISH_ROOT',Path.cwd())).resolve();REL=ROOT/'releases/v3.9.1'
meta=json.loads((REL/'manifest.json').read_text(encoding='utf-8'));sha=lambda b:hashlib.sha256(b).hexdigest()
raw=base64.b64decode(''.join((REL/'transport'/p).read_text(encoding='ascii') for p in meta['parts']),validate=True)
assert sha(raw)==meta['validated_zip_sha256']
tmp=Path(tempfile.mkdtemp(prefix='sillage391-',dir=os.environ.get('RUNNER_TEMP')))
with zipfile.ZipFile(io.BytesIO(raw)) as z:
 assert z.testzip() is None
 for n in z.namelist():assert (tmp/n).resolve().is_relative_to(tmp.resolve()),n
 z.extractall(tmp)
pack=next(p for p in tmp.iterdir() if p.is_dir());fw=(pack/'Sillage-3.9.1.fwsc').read_bytes();assert sha(fw)==meta['firmware_sha256']
identity=''.join(chr((fw[i*0x30+0x2f]-i-1)&255) for i in range(20) if fw[i*0x30+0x2f]!=0x7d);assert identity==meta['identity']
with zipfile.ZipFile(pack/'Sources Sillage 3.9.1.zip') as z:
 for n,expected in meta['source_sha256'].items():
  data=z.read(n);assert sha(data)==expected,n
  p=ROOT/n;assert p.resolve().is_relative_to(ROOT);p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(data)
meta['source_sha256_lf']={n:sha((ROOT/n).read_bytes().replace(b'\r\n',b'\n')) for n in meta['source_sha256']}
for p in (ROOT/'build/gen').glob('*.h'):
 target=ROOT/'generated'/p.name;target.parent.mkdir(exist_ok=True);shutil.copyfile(p,target)
docs=ROOT/'docs';docs.mkdir(exist_ok=True);shutil.copyfile(pack/'Web/demo.html',docs/'demo.html')
shutil.copyfile(pack/'Installer Sillage 3.9.1.html',docs/'installer.html')
p=docs/'installer.html';s=p.read_text(encoding='utf-8').replace('Ouvrir Sillage 3.9.1.html','index.html');s=s.replace('Local package. Open Ouvrir Sillage 3.9.1.html for the editor and guides. Back up your data before installing.','<a href="index.html">Sillage 3.9.1</a> · <a href="editor.html">Web editor</a> · <a href="manual-3.9.1.md">Manual</a>. Back up your data before installing.');p.write_text(s,encoding='utf-8')
assert base64.b64decode(re.search(r'const payload="([^"]+)"',s)[1])==fw
assert re.search(r'const expected="([^"]+)"',s)[1]==meta['firmware_sha256'];assert re.search(r'const product="([^"]+)"',s)[1]==meta['identity']
shutil.copyfile(pack/'Documentation/Live Jam 3.9.1 EN.txt',docs/'live-jam-3.9.1.txt')
(ROOT/'downloads').mkdir(exist_ok=True);(ROOT/'downloads/Sillage.fwsc').write_bytes(fw)
public=json.loads((REL/'public-texts.json').read_text(encoding='utf-8'))
for n,text in public.items():
 p=ROOT/n;assert p.resolve().is_relative_to(ROOT);p.parent.mkdir(parents=True,exist_ok=True);p.write_text(text,encoding='utf-8')
binaries=REL/'public-binary.json'
if binaries.exists():
 for n,encoded in json.loads(binaries.read_text(encoding='utf-8')).items():
  p=ROOT/n;assert p.resolve().is_relative_to(ROOT);p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(base64.b64decode(encoded,validate=True))

shutil.copytree(pack/'Verifications',REL/'tests',dirs_exist_ok=True)
meta['public_upload']=True;(REL/'manifest.json').write_text(json.dumps(meta,indent=2)+'\n',encoding='utf-8')
verify="""from pathlib import Path
import json,hashlib,base64,re
r=Path(__file__).resolve().parents[1];m=json.loads((r/'releases/v3.9.1/manifest.json').read_text(encoding='utf-8'));h=lambda b:hashlib.sha256(b).hexdigest();fw=(r/'downloads/Sillage.fwsc').read_bytes();assert h(fw)==m['firmware_sha256']
for n,v in m['source_sha256_lf'].items():assert h((r/n).read_bytes().replace(b'\\r\\n',b'\\n'))==v,n
s=(r/'docs/installer.html').read_text(encoding='utf-8');assert base64.b64decode(re.search(r'const payload="([^"]+)"',s)[1])==fw
print('PASS: approved 3.9.1 firmware, source inputs and installer match')
"""
(ROOT/'tools/verify_release_391.py').write_text(verify,encoding='utf-8')
subprocess.run([sys.executable,str(ROOT/'tools/verify_release_391.py')],check=True,cwd=ROOT)
dist=ROOT/'dist/release-3.9.1';dist.mkdir(parents=True,exist_ok=True)
(dist/'Sillage.fwsc').write_bytes(fw);(dist/'Sillage-3.9.1.zip').write_bytes(raw)
shutil.copyfile(pack/'Sources Sillage 3.9.1.zip',dist/'Sillage-3.9.1-sources.zip')
shutil.copyfile(docs/'quick-start-3.9.1.md',dist/'Sillage-3.9.1-Quick-Start-EN.md')
shutil.copyfile(docs/'manual-3.9.1.md',dist/'Sillage-3.9.1-Manual-FR.md')
rollback=json.loads((REL/'rollback-3.9-source.json').read_text(encoding='utf-8'))
with zipfile.ZipFile(pack/'Sources Sillage 3.9.1.zip') as source,zipfile.ZipFile(dist/'Sillage-3.9-rollback-sources.zip','w',zipfile.ZIP_DEFLATED) as out:
 for n,expected in rollback['source_sha256'].items():
  data=rollback['files'][n].encode('utf-8') if n in rollback['files'] else source.read(n)
  assert sha(data)==expected,n
  out.writestr(n,data)
 for n in source.namelist():
  if n in ('LICENSE','LICENSING.md') or n.startswith('LICENSES/'):out.writestr(n,source.read(n))
 out.writestr('build-sillage-39-vm.sh',rollback['build_script'])
(dist/'SHA256SUMS.txt').write_text(''.join(sha(p.read_bytes())+'  '+p.name+'\n' for p in sorted(dist.iterdir()) if p.is_file() and p.name!='SHA256SUMS.txt'),encoding='ascii')
assert sha((dist/'Sillage-3.9.1.zip').read_bytes())==meta['validated_zip_sha256']
paths=list(meta['source_sha256'])+list(public)+['generated','docs','downloads/Sillage.fwsc','releases/v3.9.1/manifest.json','releases/v3.9.1/tests','tools/verify_release_391.py']
if '--stage' in sys.argv:subprocess.run(['git','add','-f','--']+paths,check=True,cwd=ROOT)
print('Prepared exact validated 3.9.1 release and public pages')
