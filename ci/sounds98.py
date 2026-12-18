from pathlib import Path
from zipfile import ZipFile
from hashlib import sha256
archive=Path(__file__).with_name('Feestklanken.zip')
assert sha256(archive.read_bytes()).hexdigest()=='f7c4768f3bb7ab1e611e77321fabf216eb0ea79fd86644ef54e74c8e4f1403fb'
names='fireworks champagne valentine carnival easter kingsday liberation summer halloween lantern sinterklaas advent christmas birthday standard'.split()
with ZipFile(archive) as z:
 for f in z.namelist():
  if f.endswith('.mp3'):
   key=names[int(f[:2])-1]
   Path('dist/sounds/lente_'+Path(f).stem.lower()+'_'+key+'.mp3').write_bytes(z.read(f))
 Path('dist/sounds/bronnen.txt').write_bytes(z.read('Overzicht.txt'))
assert len(list(Path('dist/sounds').glob('lente_*.mp3')))==30
