# Script de test interactif de l'Agent IA UVCI
# Usage: .\test_agent.ps1

Write-Host "==================================================================" -ForegroundColor Cyan
Write-Host "     Agent IA UVCI - Test Interactif                            " -ForegroundColor Cyan
Write-Host "==================================================================" -ForegroundColor Cyan
Write-Host ""

# Vérifier si le .env existe
if (!(Test-Path ".env")) {
    Write-Host "Fichier .env manquant !" -ForegroundColor Red
    Write-Host ""
    Write-Host "Créez un fichier .env à partir de .env.example et ajoutez votre clé API" -ForegroundColor Yellow
    Write-Host "  cp .env.example .env" -ForegroundColor Gray
    Write-Host ""
    exit 1
}

# Activer l'environnement virtuel
if (Test-Path "venv\Scripts\Activate.ps1") {
    Write-Host "Activation de l'environnement virtuel..." -ForegroundColor Yellow
    .\venv\Scripts\Activate.ps1
}

Write-Host ""
Write-Host "Lancement du test interactif..." -ForegroundColor Green
Write-Host "==================================================================" -ForegroundColor Cyan
Write-Host ""

# Lancer le script de test
python scripts/test_manual.py
