param(
    [Parameter(Mandatory=$true)]
    [ValidateSet("I","R")]
    [string]$Mode
)

$basePath        = Split-Path -Parent $MyInvocation.MyCommand.Path
$pythonInstaller = Join-Path $basePath "packages\python\python-installer.exe"
$gameSource      = Join-Path $basePath "game\auto.py"
$gameTargetDir   = "C:\Peli"
$gameTargetFile  = Join-Path $gameTargetDir "auto.py"
$desktopPath     = [Environment]::GetFolderPath("Desktop")
$launcherPath    = Join-Path $desktopPath "Auto-peli.bat"

function Install-All {
    Write-Host "Aloitetaan asennus..."

    if (-not (Test-Path $pythonInstaller)) {
        Write-Error "Python-asennuspakettia ei löytynyt: $pythonInstaller"
        exit 1
    }

    if (-not (Test-Path $gameSource)) {
        Write-Error "Pelitiedostoa ei löytynyt: $gameSource"
        exit 1
    }

    Write-Host "Asennetaan Python..."
    Start-Process -FilePath $pythonInstaller -ArgumentList "/quiet InstallAllUsers=1 PrependPath=1 Include_pip=1" -Wait

    Start-Sleep -Seconds 5

    Write-Host "Asennetaan pygame..."
    & py -3.13 -m pip install pygame

    Write-Host "Luodaan pelikansio..."
    New-Item -ItemType Directory -Force -Path $gameTargetDir | Out-Null

    Write-Host "Kopioidaan peli..."
    Copy-Item -Path $gameSource -Destination $gameTargetFile -Force

    Write-Host "Luodaan työpöydälle käynnistin..."
    $batContent = "@echo off`r`npy -3.13 `"$gameTargetFile`"`r`npause"
    Set-Content -Path $launcherPath -Value $batContent -Encoding ASCII

    Write-Host "Asennus valmis."
    Write-Host "Työpöydälle luotiin käynnistin: $launcherPath"
}

function Remove-All {
    Write-Host "Aloitetaan poisto..."

    if (Test-Path $gameTargetDir) {
        Write-Host "Poistetaan pelikansio..."
        Remove-Item -Path $gameTargetDir -Recurse -Force
    }

    if (Test-Path $launcherPath) {
        Write-Host "Poistetaan työpöydän käynnistin..."
        Remove-Item -Path $launcherPath -Force
    }

    Write-Host "Poisto valmis."
    Write-Host "Huom: Pythonia ja pygamea ei poistettu."
}

switch ($Mode) {
    "I" { Install-All }
    "R" { Remove-All }
}