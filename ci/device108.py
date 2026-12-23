def enter(value):
 for ch in value:
  sp.check_call(['adb','shell','input','keyevent','KEYCODE_'+ch.upper()])
  time.sleep(.16)
import subprocess as sp,time,re,xml.etree.ElementTree as ET
def find(names,tap=True,exact=False):
 for i in range(35 if names[0]=='Je naam' else 12):
  time.sleep(2)
  sp.run(['adb','shell','uiautomator','dump','/sdcard/tree.xml'],stdout=sp.DEVNULL,timeout=22)
  try:tree=ET.fromstring(sp.check_output(['adb','exec-out','cat','/sdcard/tree.xml']))
  except ET.ParseError:continue
  labels=[]
  if any(n.get('text','').startswith(("Pixel Launcher isn","System UI isn")) for n in tree.iter('node')):
   wait=next(n for n in tree.iter('node') if n.get('text')=='Wait')
   x,y,r,b=map(int,re.findall(r'\d+',wait.get('bounds')))
   sp.check_call(['adb','shell','input','tap',str((x+r)//2),str((y+b)//2)])
   continue
  if 'Notities' in names:
   fields=[a for a in tree.iter('node') if a.get('class')=='android.widget.EditText']
   if i==2 and len(fields)==2:
    print('Button',[(a.get('bounds'),a.get('enabled')) for a in tree.iter('node') if a.get('class')=='android.widget.Button'],flush=True)
    sp.run(['adb','shell','input','keyevent','66'])
   print('Setup fields',[(a.get('bounds'),len(a.get('text','')),a.get('focused')) for a in fields],flush=True)
   if len(fields)==2 and i in (1,5,9):
    for a,value in zip(fields,['linde','zeilboot6357winter']):
     x,y,r,b=map(int,re.findall(r'\d+',a.get('bounds')))
     sp.check_call(['adb','shell','input','tap',str((x+r)//2),str((y+b)//2)])
     time.sleep(1)
     sp.check_call(['adb','shell','input','keycombination','KEYCODE_CTRL_LEFT','KEYCODE_A'])
     enter(value)
    find(['Mailomgeving aanmaken'])
    time.sleep(5)
    continue
  if names[0] in ('Je naam','Kies een sterk wachtwoord'):
   fields=[n for n in tree.iter('node') if n.attrib.get('class')=='android.widget.EditText']
   if len(fields)<2:
    print([a.get('text') for a in tree.iter('node') if a.get('text')][:8],flush=True)
    if i in (3,7,12,18,24):sp.run(['adb','shell','input','swipe','530','500','530','1900','450'])
    if i==15: sp.run(['adb','shell','am','start','-n','nl.webshade.mail/.MainActivity'])
    continue
   field=fields[-1 if 'wachtwoord' in names[0] else 0]
   if i<1:continue
   print('Veld',field.attrib['bounds'],field.attrib.get('password'),flush=True)
   x,y,r,b=map(int,re.findall(r'\d+',field.attrib['bounds']))
   sp.check_call(['adb','shell','input','tap',str((x+r)//2),str((y+b)//2)])
   time.sleep(1)
   return
  for node in tree.iter('node'):
   a=node.attrib
   label=(a.get('text') or a.get('content-desc') or '').strip()
   if label:labels.append(label)
   if (label in names if exact else any(x.lower() in label.lower() for x in names)) or (names==['Zoek in instellingen'] and a.get('class')=='android.widget.EditText'):
    print('Gevonden',label,flush=True)
    x,y,r,b=map(int,re.findall(r'\d+',a['bounds']))
    print(a['bounds'],a.get('class'),flush=True)
    if tap and names==['E-mail'] and (r<=x or b<=y):continue
    if tap:sp.check_call(['adb','shell','input','tap',str((x+r)//2),str((y+b)//2)])
    return
  print(labels[-5:],flush=True)
  if i in (1,5) and 'Mailomgeving aanmaken' in labels and 'Notities' in names:
   sp.check_call(['adb','shell','input','keyevent','4'])
   time.sleep(2)
   find(['Mailomgeving aanmaken'])
  if i==2 and 'Nieuw contact' in labels and 'Jouw mail begint hier' in names:
   sp.check_call(['adb','shell','input','keyevent','4'])
   time.sleep(2)
   find(['E-mail'],exact=True)
 raise AssertionError(names)
# Use hardware input in this disposable emulator for predictable field positions.
for ime in sp.check_output(['adb','shell','ime','list','-s'],text=True).splitlines():
 sp.run(['adb','shell','ime','disable',ime.strip()])
time.sleep(12)
find(['Je naam'])
time.sleep(2)
enter('linde')
time.sleep(2)
find(['Kies een sterk wachtwoord'])
time.sleep(2)
enter('zeilboot6357winter')
time.sleep(2)
find(['Mailomgeving aanmaken'])
time.sleep(6)
find(['Notities'],exact=True)
find(['Nieuwe notitie'])
find(['Delen'],False,True)
time.sleep(3)
sp.check_call(['adb','shell','uiautomator','dump','/sdcard/tree.xml'])
tree=ET.fromstring(sp.check_output(['adb','exec-out','cat','/sdcard/tree.xml']))
fields=[n for n in tree.iter('node') if n.get('class')=='android.widget.EditText']
assert fields
print('Notitievelden',[(n.get('bounds'),n.get('text')) for n in fields])
field=next((n for n in fields if 'Titel' in str(n.attrib)),fields[1 if len(fields)>3 else 0])
x,y,r,b=map(int,re.findall(r'\d+',field.get('bounds')))
sp.check_call(['adb','shell','input','tap',str((x+r)//2),str((y+b)//2)])
time.sleep(2)
enter('proef')
time.sleep(2)
find(['Delen'],exact=True)
find(['Notitie delen'],False)
find(['E-mail opstellen'],False)
find(['Tekst delen via'])
time.sleep(3)
activity=sp.check_output(['adb','shell','dumpsys','activity','activities'],text=True)
print([row[:190] for row in activity.splitlines() if 'Resumed' in row or 'ChooserActivity' in row][:10]);assert 'ChooserActivity' in activity,activity[:600]
print('Android Sharesheet geopend')
sp.check_call(['adb','shell','input','keyevent','4'])
find(['Delen'],False,True)
print('Terug bij de notitie')
