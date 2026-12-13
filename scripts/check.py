import pathlib, sys, subprocess, shutil
root=pathlib.Path(sys.argv[1])
if sys.argv[2]!='vhd': sys.exit('Only vhd is supported')
if not shutil.which('guppy'): sys.exit('Missing guppy')
subprocess.run(['guppy','version'],check=True)
for line in pathlib.Path('config/packages.list').read_text().splitlines():
    line=line.strip()
    if not line or line.startswith('#'): continue
    p=root/line
    if not p.is_file(): sys.exit(f'Missing package: {p}')
    with p.open('rb') as f:
        if f.read(8)!=b'!<arch>\n': sys.exit(f'Invalid DEB archive: {p}')
    print(f'OK {line}')
print('Package archive preflight passed; boot payload validation pending.')
