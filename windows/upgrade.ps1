$ErrorActionPreference='Stop'
$root = Join-Path $env:LOCALAPPDATA 'Programs\Webshade Mail MSI'
$old = Join-Path $PWD 'previous.msi'
Invoke-WebRequest -Uri 'https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.6.78/Webshade-Mail-Setup-0.6.78-x64.msi' -OutFile $old
if ((Get-FileHash $old).Hash -ne '6c9de972bf043cd0ec72cc036459e8569721253a9a91b2757d78bd2a7d05148e') {throw 'Onbekende vorige MSI'}
function Invoke-TestInstaller([string]$verb,[string]$path){
  $op = Start-Process msiexec.exe -ArgumentList "$verb `"$path`" /qn /norestart" -PassThru -Wait
  if ($op.ExitCode -ne 0) {throw "Windows Installer $($op.ExitCode)"}
}
$marker = Join-Path $env:LOCALAPPDATA 'Webshade Mail\profile\qa-marker.txt'
$hash = (Get-FileHash $marker).Hash
Invoke-TestInstaller /i $old
if ((Get-Content -Raw "$root\installation.json" | ConvertFrom-Json).version -ne '0.6.78') {throw 'Oude versie ontbreekt'}
$new = (Resolve-Path '.\Webshade-Mail-Setup-0.6.79-x64.msi').Path
Invoke-TestInstaller /i $new
if ((Get-Content -Raw "$root\installation.json" | ConvertFrom-Json).version -ne '0.6.79') {throw 'Upgrade mislukt'}
foreach ($file in 'index.html','todo.js','todo.css','appearance.js','app.js','profile-ui.js','profile-ui.css','sw.js') {
  if ((Get-FileHash "$root\app\dist\$file").Hash -ne (Get-FileHash "webshade-mail\dist\$file").Hash) {throw "Verouderd bestand $file"}
}
if (!(Select-String -Quiet -SimpleMatch "status.kind!=='warning'" -Path "$root\app\dist\app.js")) {throw "Statusweergave niet bijgewerkt"}
if (!(Select-String -Quiet -SimpleMatch 'To Do verplaatsen' -Path "$root\app\dist\appearance.js")) {throw 'Positiekeuze ontbreekt'}
if ((Get-FileHash $marker).Hash -ne $hash) {throw 'Testprofiel gewijzigd'}
Invoke-TestInstaller /x $new
Write-Output 'Upgrade 0.6.78 naar 0.6.79 geslaagd, interface en profiel gecontroleerd'
