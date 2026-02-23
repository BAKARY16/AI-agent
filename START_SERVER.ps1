# Script de démarrage rapide pour UVCI AI Assistant (PowerShell)
# Clic droit -> Exécuter avec PowerShell

Write-Host "==========================================" -ForegroundColor Cyan
Write-Host "  UVCI AI Assistant - Démarrage" -ForegroundColor Cyan
Write-Host "==========================================" -ForegroundColor Cyan
Write-Host ""

Set-Location Server

Write-Host "[1/3] Vérification de l'environnement..." -ForegroundColor Yellow
if (-not (Test-Path ".env")) {
    Write-Host "Fichier .env non trouvé, création depuis .env.example..." -ForegroundColor Yellow
    Copy-Item .env.example .env
    Write-Host ""
    Write-Host "ATTENTION: Veuillez éditer Server\.env et ajouter votre clé API Hugging Face" -ForegroundColor Red
    Write-Host "Clé API disponible sur: https://huggingface.co/settings/tokens" -ForegroundColor Red
    Write-Host ""
    Read-Host "Appuyez sur Entrée pour continuer"
}

Write-Host "[2/3] Création des dossiers..." -ForegroundColor Yellow
if (-not (Test-Path "logs")) { New-Item -ItemType Directory -Path "logs" | Out-Null }
if (-not (Test-Path "data\interactions")) { New-Item -ItemType Directory -Path "data\interactions" -Force | Out-Null }

Write-Host "[3/3] Démarrage du serveur..." -ForegroundColor Yellow
Write-Host ""
Write-Host "Serveur démarre sur: " -NoNewline
Write-Host "http://localhost:8001" -ForegroundColor Green
Write-Host "Documentation API: " -NoNewline
Write-Host "http://localhost:8001/docs" -ForegroundColor Green
Write-Host ""
Write-Host "Appuyez sur Ctrl+C pour arrêter le serveur" -ForegroundColor Yellow
Write-Host ""
Write-Host "==========================================" -ForegroundColor Cyan
Write-Host ""

python -m uvicorn app.main:app --host 0.0.0.0 --port 8001 --reload

Read-Host "Appuyez sur Entrée pour fermer"
