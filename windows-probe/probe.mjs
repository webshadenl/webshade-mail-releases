import {execFile} from 'node:child_process';
import {promisify} from 'node:util';
import {createLocalFontList,listLocalFonts} from '../webshade-mail/server/local-fonts.mjs';
import {existsSync} from 'node:fs';
const call=promisify(execFile);
console.log('Windows Arial file:',existsSync(process.env.SystemRoot+'/Fonts/arial.ttf'));
console.time('first call');
const first=await listLocalFonts();
console.timeEnd('first call');
console.log(first.length,first.slice(0,12));
for (const mode of ['production','debug','reference']) {
  const fonts=await createLocalFontList({execute: async (exe,args,options)=>{
    if(mode==='debug')args[4]=args[4].replaceAll('catch {}','catch {[Console]::Error.WriteLine($_.Exception.Message)}');
    if(mode==='reference')args[4]="Add-Type -AssemblyName System.Drawing; (New-Object System.Drawing.Text.InstalledFontCollection).Families | ForEach-Object {$_.Name}";
    console.time(mode);
    try {
      const result=await call(exe,args,{...options,timeout:30000});
      console.log(mode,JSON.stringify(result.stdout.slice(0,280)),result.stderr.slice(0,400));
      return result;
    } catch (e) {console.log('Failure',e.code,e.killed,e.signal,String(e.stderr).slice(0,800));throw e;}
    finally {console.timeEnd(mode);}
  }})();
  console.log(mode,fonts.length,fonts.includes('Arial'),fonts.slice(0,10));
}
