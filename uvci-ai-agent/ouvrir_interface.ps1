# Script pour ouvrir l'interface Swagger dans le navigateur
# Usage: .\ouvrir_interface.ps1

Write-Host "==================================================================" -ForegroundColor Cyan
Write-Host "     Agent IA UVCI - Ouverture de l'Interface                   " -ForegroundColor Cyan
Write-Host "==================================================================" -ForegroundColor Cyan
Write-Host ""

# Vérifier si l'API est en cours d'exécution
try {
    $response = Invoke-WebRequest -Uri "http://127.0.0.1:8000/health" -Method GET -UseBasicParsing -TimeoutSec 2
    Write-Host "L'API est en cours d'execution" -ForegroundColor Green
    Write-Host ""
    Write-Host "Ouverture de l'interface dans votre navigateur..." -ForegroundColor Yellow
    Start-Sleep -Seconds 1
    
    # Ouvrir le navigateur
    Start-Process "http://127.0.0.1:8000/docs"
    
    Write-Host ""
    Write-Host "Interface ouverte !" -ForegroundColor Green
    Write-Host ""
    Write-Host "Vous pouvez maintenant :" -ForegroundColor Cyan
    Write-Host "  1. Cliquer sur 'POST /chat'" -ForegroundColor White
    Write-Host "  2. Cliquer sur 'Try it out'" -ForegroundColor White
    Write-Host "  3. Tester l'agent avec vos questions" -ForegroundColor White
    Write-Host ""
    Write-Host "==================================================================" -ForegroundColor Cyan
}
catch {
    Write-Host "L'API ne semble pas demarree" -ForegroundColor Red
    Write-Host ""
    Write-Host "Lancez d'abord l'API avec :" -ForegroundColor Yellow
    Write-Host "  .\start_api.ps1" -ForegroundColor White
    Write-Host ""
    
    $choice = Read-Host "Voulez-vous lancer l'API maintenant? (O/N)"
    if ($choice -eq "O" -or $choice -eq "o") {
        Write-Host ""
        Write-Host "Lancement de l'API..." -ForegroundColor Green
        .\start_api.ps1
    }
}
