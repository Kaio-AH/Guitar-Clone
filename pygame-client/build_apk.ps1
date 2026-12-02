param(
    [ValidateSet("debug", "release")]
    [string]$Mode = "debug"
)

$ErrorActionPreference = "Stop"

$client = Split-Path -Parent $MyInvocation.MyCommand.Path

# O build roda em volumes Linux nomeados: montar o OneDrive/Windows direto no
# container faz o unzip do NDK travar e abortar com "EOF or read error".
foreach ($volume in @("gc-src", "gc-bz", "gc-gradle", "gc-pip")) {
    docker volume create $volume | Out-Null
}

Write-Host "Sincronizando codigo para o volume gc-src..." -ForegroundColor Cyan
docker run --rm `
    -v "${client}:/src:ro" `
    -v gc-src:/dst `
    alpine sh -c 'cd /src && tar -cf - --exclude=.venv --exclude=.buildozer --exclude=__pycache__ --exclude=build --exclude=dist --exclude=bin --exclude=.git . | tar -xf - -C /dst'

if ($LASTEXITCODE -ne 0) {
    throw "Falha ao sincronizar a fonte para o volume"
}

Write-Host "Rodando buildozer (android $Mode)..." -ForegroundColor Cyan
docker run --rm `
    -v gc-src:/home/user/hostcwd `
    -v gc-bz:/home/user/.buildozer `
    -v gc-gradle:/home/user/.gradle `
    -v gc-pip:/home/user/.cache/pip `
    kivy/buildozer -v android $Mode

if ($LASTEXITCODE -ne 0) {
    throw "Buildozer falhou com codigo $LASTEXITCODE"
}

$bin = Join-Path $client "bin"
New-Item -ItemType Directory -Force -Path $bin | Out-Null
docker run --rm `
    -v gc-src:/src:ro `
    -v "${bin}:/out" `
    alpine sh -c 'cp /src/bin/*.apk /out/'

Get-ChildItem $bin -Filter *.apk | Select-Object FullName, Length
