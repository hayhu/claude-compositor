# Lanza Antigravity CLI (agy) en modo de impresión, una sesión por carpeta, con Start-Process, salida redirigida
# y un límite de 4 minutos. No toca su configuración ni su sesión.
#   powershell -File docs/investigacion/jueces-audio/agy/lanzar.ps1 -Kit <carpeta con subcarpetas> [-Solo t01,t02]
param(
    [Parameter(Mandatory = $true)][string]$Kit,
    [string[]]$Solo = @(),
    [int]$Segundos = 240
)
$agy = Join-Path $PSScriptRoot "..\..\..\..\tools\agy\bin\agy.exe"
foreach ($d in Get-ChildItem -Directory $Kit | Sort-Object Name) {
    if ($Solo.Count -gt 0 -and -not ($Solo -contains $d.Name)) { continue }
    $sal = Join-Path $d.FullName "salida.txt"
    if ((Test-Path $sal) -and ((Get-Item $sal).Length -gt 20)) { continue }
    $prompt = Get-Content -Raw -Encoding UTF8 (Join-Path $d.FullName "prompt.txt")
    $arg = '-p "' + ($prompt -replace '"', '\"') + '"'
    $p = Start-Process -FilePath $agy -ArgumentList $arg -WorkingDirectory $d.FullName `
        -RedirectStandardOutput $sal -RedirectStandardError (Join-Path $d.FullName "error.txt") `
        -NoNewWindow -PassThru
    if (-not $p.WaitForExit($Segundos * 1000)) {
        try { $p.Kill() } catch {}
        Add-Content -Path (Join-Path $d.FullName "error.txt") -Value "TIEMPO AGOTADO ($Segundos s)"
    }
    Write-Output ("{0}: {1} bytes" -f $d.Name, (Get-Item $sal).Length)
}
