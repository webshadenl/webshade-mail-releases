import subprocess as sp,time,re,xml.etree.ElementTree as ET
def find(names,tap=True):
 for i in range(12):
  time.sleep(2)
  sp.run(['adb','shell','uiautomator','dump','/sdcard/tree.xml'],stdout=sp.DEVNULL,timeout=22)
  try:tree=ET.fromstring(sp.check_output(['adb','exec-out','cat','/sdcard/tree.xml']))
  except ET.ParseError:continue
  labels=[]
  for node in tree.iter('node'):
   a=node.attrib
   label=(a.get('text') or a.get('content-desc') or '').strip()
   if label:labels.append(label)
   if any(x.lower() in label.lower() for x in names) or (names==['Zoek in instellingen'] and a.get('class')=='android.widget.EditText'):
    print('Gevonden',label,flush=True)
    x,y,r,b=map(int,re.findall(r'\d+',a['bounds']))
    if tap:sp.check_call(['adb','shell','input','tap',str((x+r)//2),str((y+b)//2)])
    return
  print(labels[:35],flush=True)
 raise AssertionError(names)
def enter(text):
 sp.check_call(['adb','shell','input','text',text])
 time.sleep(1)
 sp.check_call(['adb','shell','input','keyevent','111'])
 time.sleep(1)
find(['Je naam'])
enter('Testprofiel')
find(['Kies een sterk wachtwoord'])
enter('TestProfiel96ABC8721')
find(['Mailomgeving aanmaken'])
time.sleep(4)
find(['Meer opties'])
find(['Instellingen'])
find(['Instellingen ·','Accounts'])
find(['Zoek in instellingen'],False)
print('Webshade Mail 0.6.96 geopend en instellingsmenu getest')
