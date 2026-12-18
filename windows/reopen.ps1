$ErrorActionPreference='Stop'
# Isolated test of the actual compiled host. A mock child records only fixed commands.
$root = Join-Path $env:RUNNER_TEMP ('reopen-'+[guid]::NewGuid())
New-Item -ItemType Directory -Path "$root\runtime","$root\app\scripts" | Out-Null
Copy-Item WebshadeMail.exe,webshade-mail\packaging\windows\Webshade-Mail.ico -Destination $root
Copy-Item (Get-Command node.exe).Source "$root\runtime\node.exe"
@'
import fs from 'node:fs';
import readline from 'node:readline';
const log = msg => fs.appendFileSync('events.txt', msg+'\n');
log('start');
console.log('MAIL_READY');
readline.createInterface({input:process.stdin}).on('line',line=>{
  log(line);
  if(line==='open' && fs.readFileSync('events.txt','utf8').split('open').length===3)process.exit(0);
});
setTimeout(()=>process.exit(0),20000);
'@ | Set-Content "$root\app\scripts\windows-start.mjs" -Encoding utf8
$link=(New-Object -ComObject WScript.Shell).CreateShortcut("$root\Mail.lnk")
$link.TargetPath="$root\WebshadeMail.exe"
$link.WorkingDirectory=$root
$link.Save()
for($cycle=0;$cycle -lt 2;$cycle++){
  Start-Process "$root\Mail.lnk"
  Start-Sleep -Seconds 3
  Start-Process "$root\Mail.lnk"
  Start-Sleep -Seconds 2
  Start-Process "$root\Mail.lnk"
  Start-Sleep -Seconds 2
  $events=(Get-Content "$root\events.txt") -join ','
  Write-Output $events
  if ($events -ne 'start,open,open') {throw 'Expected one host and two open commands'}
  Remove-Item "$root\events.txt"
}