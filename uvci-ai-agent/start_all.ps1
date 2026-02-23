# Script pour démarrer l'API ET l'interface React ensemble
# Usage: .\start_all.ps1

Write-Host ""
Write-Host "==============================================================" -ForegroundColor Cyan
Write-Host "        DÉMARRAGE COMPLET - Agent IA UVCI                   " -ForegroundColor Cyan
Write-Host "==============================================================" -ForegroundColor Cyan
Write-Host ""

# Vérifier si l'environnement virtuel Python existe
if (-not (Test-Path "venv\Scripts\Activate.ps1")) {
    Write-Host "❌ Environnement virtuel Python non trouvé" -ForegroundColor Red
    Write-Host ""
    Write-Host "Créez-le avec:" -ForegroundColor Yellow
    Write-Host "  python -m venv venv" -ForegroundColor White
    Write-Host "  .\venv\Scripts\Activate.ps1" -ForegroundColor White
    Write-Host "  pip install -r requirements.txt" -ForegroundColor White
    Write-Host ""
    exit 1
}

# Vérifier si node_modules existe
if (-not (Test-Path "frontend\node_modules")) {
    Write-Host "📦 Installation des dépendances frontend..." -ForegroundColor Yellow
    cd frontend
    npm install --legacy-peer-deps
    cd ..
    Write-Host ""
}

Write-Host "🚀 Démarrage de l'API (port 8000)..." -ForegroundColor Green

# Demarrer l'API dans un nouveau terminal
Start-Process powershell -ArgumentList "-NoExit", "-Command", "cd '$PWD'; .\venv\Scripts\Activate.ps1; python -m uvicorn src.api.main:app --reload --host 127.0.0.1 --port 8000"

Write-Host "✅ API démarrée dans un nouveau terminal" -ForegroundColor Green
Write-Host ""

Start-Sleep -Seconds 3

Write-Host "⚛️  Démarrage de l'interface React (port 3000)..." -ForegroundColor Cyan

# Démarrer le frontend dans un nouveau terminal
Start-Process powershell -ArgumentList "-NoExit", "-Command", "cd '$PWD\frontend'; npm run dev"

Write-Host "✅ Interface React démarrée dans un nouveau terminal" -ForegroundColor Cyan
Write-Host ""

Start-Sleep -Seconds 5

Write-Host "🎉 Ouverture de l'interface..." -ForegroundColor Green
Start-Process "http://localhost:3000"

Write-Host ""
Write-Host "==============================================================" -ForegroundColor Green
Write-Host "                   TOUT EST DÉMARRÉ !                        " -ForegroundColor Green
Write-Host "==============================================================" -ForegroundColor Green
Write-Host ""
Write-Host "L'interface React professionnelle est accessible sur:" -ForegroundColor Cyan
Write-Host "  👉 http://localhost:3000" -ForegroundColor White
Write-Host ""
Write-Host "L'API backend est accessible sur:" -ForegroundColor Cyan
Write-Host "  👉 http://127.0.0.1:8000" -ForegroundColor White
Write-Host "  👉 http://127.0.0.1:8000/docs (Documentation)" -ForegroundColor White
Write-Host ""
Write-Host "Pour arrêter :" -ForegroundColor Yellow
Write-Host "  • Fermez les 2 fenêtres PowerShell qui se sont ouvertes" -ForegroundColor White
Write-Host "  • Ou appuyez sur Ctrl+C dans chaque fenêtre" -ForegroundColor White
Write-Host ""
Write-Host "==============================================================" -ForegroundColor Cyan
Write-Host ""
