$ErrorActionPreference='Stop'
$root = Join-Path $env:LOCALAPPDATA 'Programs\Webshade Mail MSI'
$old = Join-Path $PWD 'previous.msi'
Invoke-WebRequest -Uri 'https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.6.80/Webshade-Mail-Setup-0.6.80-x64.msi' -OutFile $old
if ((Get-FileHash $old).Hash -ne '548927e7c58350575420383ae8e02f7babfce49c55e238ea13374bd1727fa8fd') {throw 'Onbekende vorige MSI'}
function Invoke-TestInstaller([string]$verb,[string]$path){
  $op = Start-Process msiexec.exe -ArgumentList "$verb `"$path`" /qn /norestart" -PassThru -Wait
  if ($op.ExitCode -ne 0) {throw "Windows Installer $($op.ExitCode)"}
}
$marker = Join-Path $env:LOCALAPPDATA 'Webshade Mail\profile\qa-marker.txt'
$hash = (Get-FileHash $marker).Hash
Invoke-TestInstaller /i $old
if ((Get-Content -Raw "$root\installation.json" | ConvertFrom-Json).version -ne '0.6.80') {throw 'Oude versie ontbreekt'}
$new = (Resolve-Path '.\Webshade-Mail-Setup-0.6.81-x64.msi').Path
Invoke-TestInstaller /i $new
if ((Get-Content -Raw "$root\installation.json" | ConvertFrom-Json).version -ne '0.6.81') {throw 'Upgrade mislukt'}
foreach ($file in 'index.html','todo.js','todo.css','appearance.js','app.js','message-menu.js','mail-selection.js','mail-swipe.js','mobile-mail.css','profile-ui.js','profile-ui.css','sw.js') {
  if ((Get-FileHash "$root\app\dist\$file").Hash -ne (Get-FileHash "webshade-mail\dist\$file").Hash) {throw "Verouderd bestand $file"}
}
if (!(Select-String -Quiet -SimpleMatch 'selectOnHold' -Path "$root\app\dist\app.js")) {throw 'De nieuwe mobiele selectie ontbreekt'}
if (!(Select-String -Quiet -SimpleMatch "visibleKinds=['paused','busy']" -Path "$root\app\dist\app.js")) {throw "Statusweergave niet bijgewerkt"}
if (!(Select-String -Quiet -SimpleMatch 'To Do verplaatsen' -Path "$root\app\dist\appearance.js")) {throw 'Positiekeuze ontbreekt'}
if ((Get-FileHash $marker).Hash -ne $hash) {throw 'Testprofiel gewijzigd'}
Invoke-TestInstaller /x $new
Write-Output 'Upgrade 0.6.80 naar 0.6.81 geslaagd, interface en profiel gecontroleerd'
