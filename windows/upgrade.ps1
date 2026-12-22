$ErrorActionPreference='Stop'
$root = Join-Path $env:LOCALAPPDATA 'Programs\Webshade Mail MSI'
$old = Join-Path $PWD 'previous.msi'
Invoke-WebRequest -Uri 'https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.6.120/Webshade-Mail-Setup-0.6.120-x64.msi' -OutFile $old
if ((Get-FileHash $old).Hash -ne '3a4febf964161c8068888e53d934aed21e9a8d5fef5b91ae05d1ee86b0bf959a') {throw 'Onbekende vorige MSI'}
function Invoke-TestInstaller([string]$verb,[string]$path){
  $op = Start-Process msiexec.exe -ArgumentList "$verb `"$path`" /qn /norestart" -PassThru -Wait
  if ($op.ExitCode -ne 0) {throw "Windows Installer $($op.ExitCode)"}
}
$marker = Join-Path $env:LOCALAPPDATA 'Webshade Mail\profile\qa-marker.txt'
$hash = (Get-FileHash $marker).Hash
Invoke-TestInstaller /i $old
if ((Get-Content -Raw "$root\installation.json" | ConvertFrom-Json).version -ne '0.6.120') {throw 'Oude versie ontbreekt'}
$new = (Resolve-Path '.\Webshade-Mail-Setup-0.6.121-x64.msi').Path
Invoke-TestInstaller /i $new
if ((Get-Content -Raw "$root\installation.json" | ConvertFrom-Json).version -ne '0.6.121') {throw 'Upgrade mislukt'}
foreach ($folder in 'dist','server') {
  foreach ($file in (Get-ChildItem -File -Path "webshade-mail\$folder" -Filter '*.*')) {
    if ((Get-FileHash "$root\app\$folder\$($file.Name)").Hash -ne (Get-FileHash $file.FullName).Hash) {throw "Verouderd bestand $folder/$($file.Name)"}
  }
}
foreach ($ext in 'css','js') {
  foreach ($feature in 'mail-services','server-forms') {
    if (!(Select-String -Quiet -SimpleMatch "/${feature}.${ext}?ui=0.6.121" -Path "$root\app\dist\index.html")) {throw "Serverinstelling ontbreekt ($feature.$ext)"}
  }
  if (!(Select-String -Quiet -SimpleMatch "/compose-format.${ext}?ui=0.6.121" -Path "$root\app\dist\index.html")) {throw "De nieuwe opmaakinstellingen ontbreken ($ext)"}
  if (!(Select-String -Quiet -SimpleMatch "/google-contacts.${ext}?ui=0.6.121" -Path "$root\app\dist\index.html")) {throw "Google Contacten ontbreekt ($ext)"}
}
if (!(Select-String -Quiet -SimpleMatch 'selectOnHold' -Path "$root\app\dist\app.js")) {throw 'De mobiele selectie ontbreekt'}
if (!(Select-String -Quiet -SimpleMatch "visibleKinds=['paused','busy']" -Path "$root\app\dist\app.js")) {throw "Statusweergave niet bijgewerkt"}
if (!(Select-String -Quiet -SimpleMatch 'To Do verplaatsen' -Path "$root\app\dist\appearance.js")) {throw 'Positiekeuze ontbreekt'}
if ((Get-FileHash "$root\app\server\local-fonts.mjs").Hash -ne (Get-FileHash "webshade-mail\server\local-fonts.mjs").Hash) {throw 'Verouderde lettertypemodule'}
Push-Location "$root\app"
try {
  $checkFonts = @'
import assert from 'node:assert/strict';
import {listLocalFonts} from './server/local-fonts.mjs';
import {createMailServices} from './server/mail-services.mjs';
import {createSieveSettings} from './server/sieve-settings.mjs';
assert.equal(typeof createMailServices, 'function');
assert.equal(typeof createSieveSettings, 'function');
console.log('Servermodules geladen in de geïnstalleerde Windows-app');
console.time('Windows lettertypen');
const families = await listLocalFonts();
console.timeEnd('Windows lettertypen');
console.log('Aantal Windows-families', families.length);
assert.ok(Array.isArray(families) && families.includes('Arial'), 'Windows-lettertypen ontbreken');
assert.ok(families.every(f => typeof f === 'string' && f.trim() && !/[\\/]/.test(f)));
assert.equal(new Set(families).size, families.length);
console.log(families.length + ' lokale lettertypefamilies gecontroleerd in de geïnstalleerde Windows-app');
'@
  & "$root\runtime\node.exe" --input-type=module -e $checkFonts
  if ($LASTEXITCODE -ne 0) {throw 'Lokale lettertypen niet opgehaald'}
} finally {
  Pop-Location
}
if ((Get-FileHash $marker).Hash -ne $hash) {throw 'Testprofiel gewijzigd'}
Invoke-TestInstaller /x $new
Write-Output 'Upgrade 0.6.120 naar 0.6.121 geslaagd, interface en profiel gecontroleerd'
