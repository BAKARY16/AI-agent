# Script de démarrage de l'API UVCI Agent
# Usage: .\start_api.ps1

Write-Host "==================================================================" -ForegroundColor Cyan
Write-Host "     Agent IA UVCI -  Demarrageude l'API                         " -ForegroundColor Cyan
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

# Vérifier si l'environnement virtuel existe
if (!(Test-Path "venv")) {
    Write-Host "Environnement virtuel absent" -ForegroundColor Yellow
    Write-Host "Création de l'environnement virtuel..." -ForegroundColor Yellow
    python -m venv venv
    Write-Host "Environnement virtuel créé" -ForegroundColor Green
}

# Activer l'environnement virtuel
Write-Host "Activation de l'environnement virtuel..." -ForegroundColor Yellow
.\venv\Scripts\Activate.ps1

# Vérifier si uvicorn est installé
$uvicornInstalled = pip list 2>$null | Select-String "uvicorn"
if (!$uvicornInstalled) {
    Write-Host "Installation des dépendances..." -ForegroundColor Yellow
    pip install -r requirements.txt --quiet
    Write-Host "Dépendances installées" -ForegroundColor Green
}

Write-Host ""
Write-Host "Démarrage du serveur API..." -ForegroundColor Green
Write-Host ""
Write-Host "L'API sera accessible sur :" -ForegroundColor Cyan
Write-Host "  Documentation Swagger : http://127.0.0.1:8000/docs" -ForegroundColor White
Write-Host "  Documentation ReDoc   : http://127.0.0.1:8000/redoc" -ForegroundColor White
Write-Host "  Endpoint principal    : http://127.0.0.1:8000/" -ForegroundColor White
Write-Host  ""
Write-Host "Appuyez sur CTRL+C pour arrêter le serveur" -ForegroundColor Gray
Write-Host "==================================================================" -ForegroundColor Cyan
Write-Host ""

# Démarrer l'API
python -m uvicorn src.api.main:app --reload --host 127.0.0.1 --port 8000
