$ErrorActionPreference='Stop'
$root = Join-Path $env:LOCALAPPDATA 'Programs\Webshade Mail MSI'
$old = Join-Path $PWD 'previous.msi'
Invoke-WebRequest -Uri 'https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.6.83/Webshade-Mail-Setup-0.6.83-x64.msi' -OutFile $old
if ((Get-FileHash $old).Hash -ne '7e09c4bb4b2e09ea17fc848dac4081569fe293f824766e79920ab27ab33481b7') {throw 'Onbekende vorige MSI'}
function Invoke-TestInstaller([string]$verb,[string]$path){
  $op = Start-Process msiexec.exe -ArgumentList "$verb `"$path`" /qn /norestart" -PassThru -Wait
  if ($op.ExitCode -ne 0) {throw "Windows Installer $($op.ExitCode)"}
}
$marker = Join-Path $env:LOCALAPPDATA 'Webshade Mail\profile\qa-marker.txt'
$hash = (Get-FileHash $marker).Hash
Invoke-TestInstaller /i $old
if ((Get-Content -Raw "$root\installation.json" | ConvertFrom-Json).version -ne '0.6.83') {throw 'Oude versie ontbreekt'}
$new = (Resolve-Path '.\Webshade-Mail-Setup-0.6.84-x64.msi').Path
Invoke-TestInstaller /i $new
if ((Get-Content -Raw "$root\installation.json" | ConvertFrom-Json).version -ne '0.6.84') {throw 'Upgrade mislukt'}
foreach ($file in 'index.html','todo.js','todo.css','appearance.js','app.js','rich-format.js','rich-format.css','local-fonts.js','local-fonts.css','compose-format.js','compose-format.css','appearance-layout.css','message-menu.js','mail-selection.js','mail-swipe.js','mobile-mail.css','profile-ui.js','profile-ui.css','sw.js') {
  if ((Get-FileHash "$root\app\dist\$file").Hash -ne (Get-FileHash "webshade-mail\dist\$file").Hash) {throw "Verouderd bestand $file"}
}
foreach ($ext in 'css','js') {
  if (!(Select-String -Quiet -SimpleMatch "/compose-format.${ext}?ui=0.6.84" -Path "$root\app\dist\index.html")) {throw "De nieuwe opmaakinstellingen ontbreken ($ext)"}
}
if ((Get-FileHash "$root\app\server\profile-runtime.mjs").Hash -ne (Get-FileHash "webshade-mail\server\profile-runtime.mjs").Hash) {throw 'Verouderd profielbeheer'}
if (!(Select-String -Quiet -SimpleMatch 'selectOnHold' -Path "$root\app\dist\app.js")) {throw 'De mobiele selectie ontbreekt'}
if (!(Select-String -Quiet -SimpleMatch "visibleKinds=['paused','busy']" -Path "$root\app\dist\app.js")) {throw "Statusweergave niet bijgewerkt"}
if (!(Select-String -Quiet -SimpleMatch 'To Do verplaatsen' -Path "$root\app\dist\appearance.js")) {throw 'Positiekeuze ontbreekt'}
if ((Get-FileHash "$root\app\server\local-fonts.mjs").Hash -ne (Get-FileHash "webshade-mail\server\local-fonts.mjs").Hash) {throw 'Verouderde lettertypemodule'}
Push-Location "$root\app"
try {
  $checkFonts = @'
import assert from 'node:assert/strict';
import {listLocalFonts} from './server/local-fonts.mjs';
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
Write-Output 'Upgrade 0.6.83 naar 0.6.84 geslaagd, interface en profiel gecontroleerd'
