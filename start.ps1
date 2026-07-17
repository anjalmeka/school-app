# Start School ERP web app (backend + UI on one URL)
$python = "C:\Program Files\Python312\python.exe"
if (-not (Test-Path $python)) {
    $python = "python"
}

Write-Host "Starting School ERP at http://127.0.0.1:5000"
Write-Host "Press Ctrl+C to stop."
Write-Host ""

Set-Location "$PSScriptRoot\backend"
& $python app.py
