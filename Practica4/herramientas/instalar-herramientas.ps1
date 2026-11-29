# Practica 4 - Descarga, comprobacion e instalacion de todas las herramientas
# Uso (PowerShell normal, no hace falta administrador):
#   powershell -ExecutionPolicy Bypass -File <ruta>\instalar-herramientas.ps1
#
# Deja todo en %USERPROFILE%\sl-p4\
#   descargas\     ficheros originales descargados
#   herramientas\  maketzx, maketzx-gui, tapir, fuse-utils (descomprimidos)
#   grabaciones\   aqui se guardan los wav de Audacity
#   capturas\      pantallazos
# Audacity y FUSE se instalan con su asistente normal (hay que pulsar Siguiente).

$ErrorActionPreference = 'Stop'
$ProgressPreference = 'SilentlyContinue'

$base = Join-Path $env:USERPROFILE 'sl-p4'
$desc = Join-Path $base 'descargas'
$herr = Join-Path $base 'herramientas'
foreach ($d in @($desc, $herr, (Join-Path $base 'grabaciones'), (Join-Path $base 'capturas'))) {
    New-Item -ItemType Directory -Force -Path $d | Out-Null
}

# Nombre, URL, SHA-256 comprobado el 2026-11-29, carpeta de destino (vacia = instalador)
$ficheros = @(
    @{ n = 'audacity-win-4.0.2-x86_64.msi'
       u = 'https://github.com/audacity/audacity/releases/download/Audacity-4.0.2/audacity-win-4.0.2-x86_64.msi'
       h = 'ff6cad670befee96fee563056965fa5e17bfa8c7ea3aba10c461c18799409e22'; d = '' },
    @{ n = 'fuse-1.10.1-win32-setup.exe'
       u = 'https://downloads.sourceforge.net/project/fuse-emulator/fuse/1.10.1/fuse-1.10.1-win32-setup.exe'
       h = '5976aa127a9774c80626c4c275bde7c1b07c61543dc2b695e565f24e4059764e'; d = '' },
    @{ n = 'fuse-utils-1.5.1-win32.zip'
       u = 'https://downloads.sourceforge.net/project/fuse-emulator/fuse-utils/1.5.1/fuse-utils-1.5.1-win32.zip'
       h = 'daf7c2e933cdd74c24cbbc2f803b41203cd8cd116754c281f0af5c57cc5bad66'; d = 'fuse-utils' },
    @{ n = 'mtzx233w.zip'
       u = 'https://archive.org/download/mtzx_20230715/mtzx233w.zip'
       h = '70b983dabe4afd6f0aa16d26dfcb98def66555ddb57df0b963b2653ad24f28f9'; d = 'maketzx' },
    @{ n = 'mtzxwgui050beta.zip'
       u = 'https://archive.org/download/mtzx_20230715/mtzxwgui050beta.zip'
       h = '709e8369ea60abbc36da691f1bfac9c42db175a13f100b5f72603870a8db509a'; d = 'maketzx' },
    @{ n = 'tapir1.0.zip'
       u = 'https://worldofspectrum.net/pub/sinclair/tools/pc/tapir1.0.zip'
       h = 'dbe8316a0819196bee2cadfdaae4d082199d8f2a62ac9c12ea13cf07b77a7ab8'; d = 'tapir' }
)

$errores = 0
foreach ($f in $ficheros) {
    $dest = Join-Path $desc $f.n
    if (-not (Test-Path $dest)) {
        Write-Host "Descargando $($f.n) ..."
        Invoke-WebRequest -Uri $f.u -OutFile $dest -UserAgent 'Wget/1.21' -UseBasicParsing
    }
    $h = (Get-FileHash -Algorithm SHA256 $dest).Hash.ToLower()
    if ($h -ne $f.h) {
        Write-Host "  ERROR: el hash de $($f.n) no coincide ($h). No se usa." -ForegroundColor Red
        Remove-Item $dest
        $errores++
        continue
    }
    Write-Host "  OK  $($f.n)" -ForegroundColor Green
    Unblock-File $dest
    if ($f.d -ne '') {
        $carpeta = Join-Path $herr $f.d
        Expand-Archive -Force -Path $dest -DestinationPath $carpeta
        Get-ChildItem -Recurse $carpeta | Unblock-File
    }
}

if ($errores -gt 0) {
    Write-Host "`nHay $errores fichero(s) con error: no sigo con los instaladores." -ForegroundColor Red
    exit 1
}

Write-Host "`nInstalando Audacity (asistente: Siguiente / Instalar / Finalizar) ..."
Start-Process msiexec.exe -ArgumentList @('/i', "`"$(Join-Path $desc 'audacity-win-4.0.2-x86_64.msi')`"") -Wait

Write-Host "Instalando FUSE (asistente: Siguiente / Instalar / Finalizar) ..."
Start-Process (Join-Path $desc 'fuse-1.10.1-win32-setup.exe') -Wait

Write-Host "`nResumen:" -ForegroundColor Cyan
Get-ChildItem -Recurse -Filter *.exe $herr | ForEach-Object { Write-Host "  $($_.FullName)" }
Write-Host "Carpeta de trabajo: $base"
Write-Host "Listo."
