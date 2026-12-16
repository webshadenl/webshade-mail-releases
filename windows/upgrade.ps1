$ErrorActionPreference='Stop'
$root = Join-Path $env:LOCALAPPDATA 'Programs\Webshade Mail MSI'
$old = Join-Path $PWD 'previous.msi'
Invoke-WebRequest -Uri 'https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.6.77/Webshade-Mail-Setup-0.6.77-x64.msi' -OutFile $old
if ((Get-FileHash $old).Hash -ne 'ee61c1372afb9b1a47e4ba592f7802403f6f44e7d149cb8de383c78294f0172d') {throw 'Onbekende vorige MSI'}
function Invoke-TestInstaller([string]$verb,[string]$path){
  $op = Start-Process msiexec.exe -ArgumentList "$verb `"$path`" /qn /norestart" -PassThru -Wait
  if ($op.ExitCode -ne 0) {throw "Windows Installer $($op.ExitCode)"}
}
$marker = Join-Path $env:LOCALAPPDATA 'Webshade Mail\profile\qa-marker.txt'
$hash = (Get-FileHash $marker).Hash
Invoke-TestInstaller /i $old
if ((Get-Content -Raw "$root\installation.json" | ConvertFrom-Json).version -ne '0.6.77') {throw 'Oude versie ontbreekt'}
$new = (Resolve-Path '.\Webshade-Mail-Setup-0.6.78-x64.msi').Path
Invoke-TestInstaller /i $new
if ((Get-Content -Raw "$root\installation.json" | ConvertFrom-Json).version -ne '0.6.78') {throw 'Upgrade mislukt'}
foreach ($file in 'index.html','todo.js','todo.css','appearance.js','app.js','sw.js') {
  if ((Get-FileHash "$root\app\dist\$file").Hash -ne (Get-FileHash "webshade-mail\dist\$file").Hash) {throw "Verouderd bestand $file"}
}
if (!(Select-String -Quiet -SimpleMatch 'todo-grip' -Path "$root\app\dist\todo.js")) {throw 'Greepje ontbreekt'}
if (!(Select-String -Quiet -SimpleMatch 'To Do verplaatsen' -Path "$root\app\dist\appearance.js")) {throw 'Positiekeuze ontbreekt'}
if ((Get-FileHash $marker).Hash -ne $hash) {throw 'Testprofiel gewijzigd'}
Invoke-TestInstaller /x $new
Write-Output 'Upgrade 0.6.77 naar 0.6.78 geslaagd, interface en profiel gecontroleerd'
