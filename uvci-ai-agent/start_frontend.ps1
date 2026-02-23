# Script de démarrage du Frontend React
# IMPORTANT: Le backend doit être démarré avant (../Server/run.py)

Write-Host "==================================================================" -ForegroundColor Cyan
Write-Host "   UVCI AI Assistant - Démarrage du Frontend React               " -ForegroundColor Cyan
Write-Host "==================================================================" -ForegroundColor Cyan
Write-Host ""

# Vérifier si le backend est démarré
Write-Host "🔍 Vérification du backend..." -ForegroundColor Yellow
try {
    $response = Invoke-WebRequest -Uri "http://localhost:8001/api/health" -UseBasicParsing -TimeoutSec 2 -ErrorAction Stop
    Write-Host "✅ Backend actif sur http://localhost:8001" -ForegroundColor Green
} catch {
    Write-Host "⚠️  ATTENTION: Le backend ne semble pas démarré !" -ForegroundColor Red
    Write-Host ""
    Write-Host "Pour démarrer le backend:" -ForegroundColor Yellow
    Write-Host "  1. Ouvrir un nouveau terminal" -ForegroundColor White
    Write-Host "  2. cd ..\Server" -ForegroundColor White
    Write-Host "  3. python run.py" -ForegroundColor White
    Write-Host ""
    $continue = Read-Host "Continuer quand même ? (o/N)"
    if ($continue -ne "o" -and $continue -ne "O") {
        Write-Host "Arrêt." -ForegroundColor Red
        exit 1
    }
}

# Se placer dans le dossier frontend
Write-Host ""
Write-Host "📁 Navigation vers frontend/..." -ForegroundColor Yellow
Set-Location -Path "frontend"

# Vérifier si node_modules existe
if (-not (Test-Path "node_modules")) {
    Write-Host "📦 Installation des dépendances npm..." -ForegroundColor Yellow
    npm install
    if ($LASTEXITCODE -ne 0) {
        Write-Host "❌ Erreur lors de l'installation" -ForegroundColor Red
        exit 1
    }
    Write-Host "✅ Dépendances installées" -ForegroundColor Green
    Write-Host ""
}

Write-Host "🚀 Démarrage du serveur de développement Vite..." -ForegroundColor Cyan
Write-Host ""
Write-Host "L'interface va démarrer sur:" -ForegroundColor Green
Write-Host "  👉 http://localhost:5173" -ForegroundColor White
Write-Host ""
Write-Host "Backend API:" -ForegroundColor Green
Write-Host "  👉 http://localhost:8001" -ForegroundColor White
Write-Host ""
Write-Host "Appuyez sur Ctrl+C pour arrêter" -ForegroundColor Yellow
Write-Host "==================================================================" -ForegroundColor Cyan
Write-Host ""

# Démarrer le serveur Vite
npm run dev
