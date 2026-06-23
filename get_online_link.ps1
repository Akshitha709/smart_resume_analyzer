param([string]$LocalIP = "192.168.31.54")

$linksFile = Join-Path $PSScriptRoot "MY_LINKS.txt"
$onlineUrl = ""

# Wait for Flask
$ready = $false
for ($i = 0; $i -lt 15; $i++) {
    try {
        $r = Invoke-WebRequest -Uri "http://127.0.0.1:5000" -UseBasicParsing -TimeoutSec 2
        if ($r.StatusCode -eq 200) { $ready = $true; break }
    } catch {}
    Start-Sleep -Seconds 1
}

if (-not $ready) {
    Write-Host "ERROR: Flask not running. Start app.py first." -ForegroundColor Red
    exit 1
}

Write-Host ""
Write-Host "Starting public tunnel..." -ForegroundColor Cyan

$psi = New-Object System.Diagnostics.ProcessStartInfo
$psi.FileName = "npx"
$psi.Arguments = "-y cloudflared tunnel --url http://127.0.0.1:5000"
$psi.UseShellExecute = $false
$psi.RedirectStandardOutput = $true
$psi.RedirectStandardError = $true
$psi.CreateNoWindow = $true

$proc = New-Object System.Diagnostics.Process
$proc.StartInfo = $psi

$handler = {
    param($sender, $e)
    if ($e.Data -match 'https://[a-z0-9-]+\.trycloudflare\.com') {
        $script:onlineUrl = $Matches[0]
        Write-Host ""
        Write-Host "============================================================" -ForegroundColor Green
        Write-Host "  ONLINE LINK (share with anyone, anywhere):" -ForegroundColor Green
        Write-Host "  $script:onlineUrl" -ForegroundColor Yellow
        Write-Host "============================================================" -ForegroundColor Green
        Write-Host ""

        $content = Get-Content $linksFile -Raw -ErrorAction SilentlyContinue
        $onlineSection = @"

LINK 3 - ONLINE (any phone/laptop, any network)
  $script:onlineUrl

"@
        if ($content -match "LINK 3 - ONLINE") {
            $content = $content -replace "(?s)LINK 3 - ONLINE.*?(?=\r?\n=|$)", $onlineSection.TrimEnd()
        } else {
            $content += "`n$onlineSection"
        }
        Set-Content -Path $linksFile -Value $content.TrimEnd()
        Add-Content -Path $linksFile -Value "`n============================================================"
    }
    if ($e.Data) { Write-Host $e.Data }
}

$proc.add_OutputDataReceived($handler)
$proc.add_ErrorDataReceived($handler)
$proc.Start() | Out-Null
$proc.BeginOutputReadLine()
$proc.BeginErrorReadLine()

Write-Host "Tunnel running. Press Ctrl+C to stop online link." -ForegroundColor Gray
Write-Host ""
Write-Host "SUMMARY - Open these on any device:" -ForegroundColor White
Write-Host "  Laptop:     http://127.0.0.1:5000"
Write-Host "  Same WiFi:  http://${LocalIP}:5000"
Write-Host "  Online:     (appears above in ~30 sec)"
Write-Host ""

try {
    $proc.WaitForExit()
} finally {
    if (-not $proc.HasExited) { $proc.Kill() }
}
