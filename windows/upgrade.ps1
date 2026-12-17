$ErrorActionPreference='Stop'
$root = Join-Path $env:LOCALAPPDATA 'Programs\Webshade Mail MSI'
$old = Join-Path $PWD 'previous.msi'
Invoke-WebRequest -Uri 'https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.6.81/Webshade-Mail-Setup-0.6.81-x64.msi' -OutFile $old
if ((Get-FileHash $old).Hash -ne '6a3de7d716fe31155c6594c0fa90a1c4508b9a978388d67f1c114ab2547b6061') {throw 'Onbekende vorige MSI'}
function Invoke-TestInstaller([string]$verb,[string]$path){
  $op = Start-Process msiexec.exe -ArgumentList "$verb `"$path`" /qn /norestart" -PassThru -Wait
  if ($op.ExitCode -ne 0) {throw "Windows Installer $($op.ExitCode)"}
}
$marker = Join-Path $env:LOCALAPPDATA 'Webshade Mail\profile\qa-marker.txt'
$hash = (Get-FileHash $marker).Hash
Invoke-TestInstaller /i $old
if ((Get-Content -Raw "$root\installation.json" | ConvertFrom-Json).version -ne '0.6.81') {throw 'Oude versie ontbreekt'}
$new = (Resolve-Path '.\Webshade-Mail-Setup-0.6.82-x64.msi').Path
Invoke-TestInstaller /i $new
if ((Get-Content -Raw "$root\installation.json" | ConvertFrom-Json).version -ne '0.6.82') {throw 'Upgrade mislukt'}
foreach ($file in 'index.html','todo.js','todo.css','appearance.js','app.js','rich-format.js','rich-format.css','appearance-layout.css','message-menu.js','mail-selection.js','mail-swipe.js','mobile-mail.css','profile-ui.js','profile-ui.css','sw.js') {
  if ((Get-FileHash "$root\app\dist\$file").Hash -ne (Get-FileHash "webshade-mail\dist\$file").Hash) {throw "Verouderd bestand $file"}
}
if (!(Select-String -Quiet -SimpleMatch 'selectOnHold' -Path "$root\app\dist\app.js")) {throw 'De mobiele selectie ontbreekt'}
if (!(Select-String -Quiet -SimpleMatch "visibleKinds=['paused','busy']" -Path "$root\app\dist\app.js")) {throw "Statusweergave niet bijgewerkt"}
if (!(Select-String -Quiet -SimpleMatch 'To Do verplaatsen' -Path "$root\app\dist\appearance.js")) {throw 'Positiekeuze ontbreekt'}
if ((Get-FileHash $marker).Hash -ne $hash) {throw 'Testprofiel gewijzigd'}
Invoke-TestInstaller /x $new
Write-Output 'Upgrade 0.6.81 naar 0.6.82 geslaagd, interface en profiel gecontroleerd'
