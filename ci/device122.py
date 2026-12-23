def enter(value):
 time.sleep(2)
 sp.check_call(['adb','shell','input','keyevent',*['KEYCODE_'+c.upper() for c in value]])
 time.sleep(2)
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
  if 'Account toevoegen' in names:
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
   if names==['Synchronisatieperiode'] and a.get('class')=='android.widget.TextView':continue
   if (label in names if exact else any(x.lower() in label.lower() for x in names)) or (names==['Zoek in instellingen'] and a.get('class')=='android.widget.EditText'):
    print('Gevonden',label,flush=True)
    x,y,r,b=map(int,re.findall(r'\d+',a['bounds']))
    print(a['bounds'],a.get('class'),flush=True)
    if tap and names==['E-mail'] and (r<=x or b<=y):continue
    if tap:sp.check_call(['adb','shell','input','tap',str((x+r)//2),str((y+b)//2)])
    return
  print(labels[-15:],flush=True)
  if names==['Synchronisatieperiode'] and i==1:print([n.attrib for n in tree.iter('node') if 'Synchronisatieperiode' in str(n.attrib)],flush=True)
  if names==['14 dagen'] and i in (0,2,4):sp.run(['adb','shell','input','swipe','550','1830','550','850','425'])
  if names==['Accounts importeren'] and i==1:sp.run(['adb','shell','input','keyevent','4'])
  if i in (1,5) and 'Mailomgeving aanmaken' in labels and 'Account toevoegen' in names:
   sp.check_call(['adb','shell','input','keyevent','4'])
   time.sleep(2)
   find(['Mailomgeving aanmaken'])
  if i==2 and 'Nieuw contact' in labels and 'Jouw mail begint hier' in names:
   sp.check_call(['adb','shell','input','keyevent','4'])
   time.sleep(2)
   find(['E-mail'],exact=True)
 raise AssertionError(names)
sp.check_call(['adb','shell','settings','put','secure','show_ime_with_hard_keyboard','0'])
time.sleep(28)
find(['Je naam'])
time.sleep(2)
enter('linde')
sp.run(['adb','shell','input','keyevent','111'])
time.sleep(2)
find(['Kies een sterk wachtwoord'])
time.sleep(2)
enter('zeilboot6357winter')
sp.run(['adb','shell','input','keyevent','111'])
time.sleep(2)
find(['Mailomgeving aanmaken'])
time.sleep(6)
find(['Account toevoegen'])
find(['Kies je account'],False)
sp.run(['adb','shell','input','swipe','790','1640','790','800','550'])
time.sleep(2)
find(['Synchronisatieperiode'])
time.sleep(2)
for i in range(6):
 sp.run(['adb','shell','uiautomator','dump','/sdcard/tree.xml'],stdout=sp.DEVNULL,timeout=22)
 tree=ET.fromstring(sp.check_output(['adb','exec-out','cat','/sdcard/tree.xml']))
 items=[(n.get('text'),n.get('checked'),n.get('selected')) for n in tree.iter('node') if 'dagen' in n.get('text','')]
 print('Selectie',items,flush=True)
 if any(t=='14 dagen' and (c=='true' or sel=='true') for t,c,sel in items):break
 if not items:
  print([(n.get('text','')[:34],n.get('class'),n.get('bounds')) for n in tree.iter('node') if n.get('text')][-12:],flush=True)
  if any(n.get('text')=='Select color' for n in tree.iter('node')):sp.run(['adb','shell','input','keyevent','4'])
  find(['Synchronisatieperiode'])
 time.sleep(2)
else:raise AssertionError('Controleer de standaardselectie')
find(['14 dagen'],True,True)
time.sleep(1)
print('Synchronisatieperiode 14 dagen bevestigd',flush=True)
sp.run(['adb','shell','input','keyevent','4'])
time.sleep(2)
find(['Accounts importeren'])
find(['QR-code scannen'])
time.sleep(4)
find(['Of kies een foto'],False)
print('Importwizard en QR-scherm geopend op Android 0.6.122')
