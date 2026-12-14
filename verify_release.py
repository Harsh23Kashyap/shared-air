import hashlib,json,subprocess,tempfile,sys
from pathlib import Path
root=Path(__file__).resolve().parent
for name,h in json.loads((root/'FROZEN.json').read_text()).items():assert hashlib.sha256((root/name).read_bytes()).hexdigest()==h,name
with tempfile.TemporaryDirectory() as tmp:
 subprocess.run([sys.executable,str(root/'study.py'),tmp],check=True)
 assert (Path(tmp)/'results.json').read_bytes()==(root/'results/results.json').read_bytes()
 subprocess.run([sys.executable,str(root/'check.py'),str(Path(tmp)/'results.json')],check=True)
for name,h in json.loads((root/'WEBSITE_RELEASE.json').read_text()).items():assert hashlib.sha256((root/name).read_bytes()).hexdigest()==h,name
print('Frozen study, fresh census, exhaustive completion reference and website hashes passed.')
