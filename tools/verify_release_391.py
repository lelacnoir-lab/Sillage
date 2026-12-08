from pathlib import Path
import json,hashlib,base64,re
r=Path(__file__).resolve().parents[1];m=json.loads((r/'releases/v3.9.1/manifest.json').read_text(encoding='utf-8'));h=lambda b:hashlib.sha256(b).hexdigest();fw=(r/'downloads/Sillage.fwsc').read_bytes();assert h(fw)==m['firmware_sha256']
for n,v in m['source_sha256_lf'].items():assert h((r/n).read_bytes().replace(b'\r\n',b'\n'))==v,n
s=(r/'docs/installer.html').read_text(encoding='utf-8');assert base64.b64decode(re.search(r'const payload="([^"]+)"',s)[1])==fw
print('PASS: approved 3.9.1 firmware, source inputs and installer match')
