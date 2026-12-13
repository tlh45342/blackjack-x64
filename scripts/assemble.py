import pathlib,sys,subprocess,tarfile,io,hashlib
root=pathlib.Path(sys.argv[1]); build=pathlib.Path('build'); build.mkdir(exist_ok=True); pathlib.Path('dist').mkdir(exist_ok=True)
paths=[root/l.strip() for l in pathlib.Path('config/packages.list').read_text().splitlines() if l.strip() and not l.startswith('#')]
for name,member in [('blackjack-boot','boot.bin'),('blackjack-kernel','kernel.bin')]:
 p=next(p for p in paths if p.name.startswith(name+'_')); data=p.read_bytes(); pos=8
 while pos<len(data):
  h=data[pos:pos+60]; n=h[:16].decode().strip().rstrip('/'); size=int(h[48:58]); payload=data[pos+60:pos+60+size]; pos+=60+size+size%2
  if n=='data.tar':
   with tarfile.open(fileobj=io.BytesIO(payload)) as t: (build/member).write_bytes(t.extractfile('./boot/'+member).read())
   break
 else: sys.exit('Missing boot payload '+name)
image=build/'blackjack.vhd'
subprocess.run([sys.executable,'scripts/mkvhd.py','--boot',str(build/'boot.bin'),'--kernel',str(build/'kernel.bin'),'--output',str(image)],check=True)
cmd=['use -i build/blackjack.vhd /dev/a','partscan /dev/a','mkfs.ext2 /dev/a1 --label BLACKJACK','mount -t ext2 /dev/a1 /mnt']
cmd += ['mkdir /mnt/'+d for d in ['bin','etc','boot','home','tmp','usr','usr/bin','usr/sbin','usr/local','usr/local/bin','usr/local/sbin','sbin','root']]
cmd += ['pkg install local:'+p.resolve().as_posix()+' /mnt' for p in paths]
cmd += ['lget /mnt/bin/sh build/verify-sh','lget /mnt/bin/ls build/verify-ls','lget /mnt/etc/os-release build/verify-os-release','fsck.ext2 /dev/a1','umount /mnt']
(build/'assemble.txt').write_text('\n'.join(cmd)+'\n')
for n in ['verify-sh','verify-ls','verify-os-release']: (build/n).unlink(missing_ok=True)
r=subprocess.run(['guppy','do',str(build/'assemble.txt')],capture_output=True,text=True); print(r.stdout); print(r.stderr); (build/'assemble.log').write_text(r.stdout+r.stderr)
if r.returncode or any(not (build/n).is_file() for n in ['verify-sh','verify-ls','verify-os-release']) or 'errors=0' not in r.stdout: sys.exit('Assembly verification failed; see build/assemble.log')
image.replace('dist/blackjack.vhd')
