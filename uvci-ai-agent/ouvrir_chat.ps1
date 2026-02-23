# Script pour ouvrir l'interface de chat UVCI
# Usage: .\ouvrir_chat.ps1

Write-Host "==================================================================" -ForegroundColor Cyan
Write-Host "     Agent IA UVCI - Ouverture Interface de Chat               " -ForegroundColor Cyan
Write-Host "==================================================================" -ForegroundColor Cyan
Write-Host ""

# Vérifier si l'API est en cours d'exécution
try {
    $response = Invoke-WebRequest -Uri "http://127.0.0.1:8000/health" -Method GET -UseBasicParsing -TimeoutSec 2
    Write-Host "✅ L'API est en cours d'execution" -ForegroundColor Green
    Write-Host ""
    Write-Host "🚀 Ouverture de l'interface de chat..." -ForegroundColor Yellow
    Start-Sleep -Seconds 1
    
    # Ouvrir le navigateur sur l'interface de chat
    Start-Process "http://127.0.0.1:8000"
    
    Write-Host ""
    Write-Host "✨ Interface de chat ouverte !" -ForegroundColor Green
    Write-Host ""
    Write-Host "💬 Vous pouvez maintenant discuter avec l'agent" -ForegroundColor Cyan
    Write-Host ""
    Write-Host "Questions exemples:" -ForegroundColor Yellow
    Write-Host "  • Explique-moi les reseaux de neurones" -ForegroundColor White
    Write-Host "  • Genere des exercices Python niveau facile" -ForegroundColor White
    Write-Host "  • Recherche des cours sur l'IA" -ForegroundColor White
    Write-Host ""
    
} catch {
    Write-Host ""
    Write-Host "L'API n'est pas accessible sur http://127.0.0.1:8000" -ForegroundColor Red
    Write-Host ""
    Write-Host "Pour demarrer l'API, executez:" -ForegroundColor Yellow
    Write-Host "  .\start_api.ps1" -ForegroundColor White
    Write-Host ""
    Write-Host "Puis reessayez:" -ForegroundColor Yellow
    Write-Host "  .\ouvrir_chat.ps1" -ForegroundColor White
    Write-Host ""
}

Write-Host "==================================================================" -ForegroundColor Cyan
Write-Host ""
