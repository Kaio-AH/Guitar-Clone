param(
    [ValidateSet("debug", "release")]
    [string]$Mode = "debug"
)

$ErrorActionPreference = "Stop"

$client = Split-Path -Parent $MyInvocation.MyCommand.Path
$cache = Join-Path $env:LOCALAPPDATA "GuitarCloneBuildAndroid"
foreach ($sub in @("buildozer", "gradle", "android", "pip")) {
    New-Item -ItemType Directory -Force -Path (Join-Path $cache $sub) | Out-Null
}

docker run --rm `
    -v "${client}:/home/user/hostcwd" `
    -v "$(Join-Path $cache 'buildozer'):/home/user/.buildozer" `
    -v "$(Join-Path $cache 'gradle'):/home/user/.gradle" `
    -v "$(Join-Path $cache 'android'):/home/user/.android" `
    -v "$(Join-Path $cache 'pip'):/home/user/.cache/pip" `
    kivy/buildozer -v android $Mode

if ($LASTEXITCODE -ne 0) {
    throw "Buildozer falhou com codigo $LASTEXITCODE"
}

Get-ChildItem (Join-Path $client "bin") -Filter *.apk | Select-Object FullName, Length
