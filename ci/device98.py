import subprocess as sp,time,re,xml.etree.ElementTree as ET
def find(names,tap=True,exact=False):
 for i in range(12):
  time.sleep(2)
  sp.run(['adb','shell','uiautomator','dump','/sdcard/tree.xml'],stdout=sp.DEVNULL,timeout=22)
  try:tree=ET.fromstring(sp.check_output(['adb','exec-out','cat','/sdcard/tree.xml']))
  except ET.ParseError:continue
  labels=[]
  if names[0] in ('Je naam','Kies een sterk wachtwoord'):
   fields=[n for n in tree.iter('node') if n.attrib.get('class')=='android.widget.EditText']
   if len(fields)<2:continue
   field=fields[-1 if 'wachtwoord' in names[0] else 0]
   print('Veld',field.attrib['bounds'],field.attrib.get('password'),flush=True)
   x,y,r,b=map(int,re.findall(r'\d+',field.attrib['bounds']))
   sp.check_call(['adb','shell','input','tap',str((x+r)//2),str((y+b)//2)])
   time.sleep(1)
   return
  if names==['mail-select']:
   controls=[n.attrib for n in tree.iter('node') if 'Mailgeluid' in (n.attrib.get('text') or n.attrib.get('content-desc') or '') and 'beluisteren' not in (n.attrib.get('text') or n.attrib.get('content-desc') or '')]
   if not controls:continue
   print('Keuzelijsten',[(c['class'],c['bounds']) for c in controls],flush=True)
   field=next((c for c in controls if c['class']=='android.widget.Spinner'), controls[-1])
   x,y,r,b=map(int,re.findall(r'\d+',field['bounds']))
   sp.check_call(['adb','shell','input','tap',str((x+r)//2),str((y+b)//2)])
   return
  for node in tree.iter('node'):
   a=node.attrib
   label=(a.get('text') or a.get('content-desc') or '').strip()
   if label:labels.append(label)
   if (label in names if exact else any(x.lower() in label.lower() for x in names)) or (names==['Zoek in instellingen'] and a.get('class')=='android.widget.EditText'):
    print('Gevonden',label,flush=True)
    x,y,r,b=map(int,re.findall(r'\d+',a['bounds']))
    if tap:sp.check_call(['adb','shell','input','tap',str((x+r)//2),str((y+b)//2)])
    return
  print(labels[:35],flush=True)
 raise AssertionError(names)
def enter(text):
 sp.check_call(['adb','shell','input','text',text])
 time.sleep(1)
 sp.check_call(['adb','shell','input','keyevent','4'])
 time.sleep(1)
find(['Je naam'])
enter('Testprofiel')
find(['Kies een sterk wachtwoord'])
sp.check_call(['adb','shell','input','text','TestProfiel96ABC8721'])
time.sleep(1)
sp.check_call(['adb','shell','input','keyevent','66'])
time.sleep(3)
time.sleep(4)
find(['Instellingen'])
find(['Zoek in instellingen'],False)
find(['Weergave & bediening'],False)
find(['Geluid en herinneringen'])
find(['Meldingen'],exact=True)
find(['mail-select'])
find(['Lentegloed · Zijde'])
find(['Geluid laten meewisselen met het logo'])
find(['mail-select'])
find(['Lentegloed · Parel'])
find(['Alle thema’s beluisteren'])
find(['Afspelen'])
time.sleep(2)
print('Webshade Mail 0.6.98 geopend, beide tonen gekozen, themaschakelaar en voorbeluisteren getest')
