# Script de nettoyage - Transformer uvci-ai-agent en Frontend uniquement
Write-Host "Nettoyage de uvci-ai-agent..." -ForegroundColor Cyan

Set-Location "c:\Users\USER\Documents\Mes projets\Projet-Fablab\Recherche\Ai-agent\uvci-ai-agent"

# Supprimer les fichiers backend Python
Write-Host "Suppression des fichiers backend Python..." -ForegroundColor Yellow
Remove-Item -Force -ErrorAction SilentlyContinue requirements.txt
Remove-Item -Force -ErrorAction SilentlyContinue test_api_quick.py
Remove-Item -Force -ErrorAction SilentlyContinue test_complete_system.py
Remove-Item -Force -ErrorAction SilentlyContinue Dockerfile
Remove-Item -Force -ErrorAction SilentlyContinue docker-compose.yml
Remove-Item -Force -ErrorAction SilentlyContinue .env
Remove-Item -Force -ErrorAction SilentlyContinue .env.example
Remove-Item -Force -ErrorAction SilentlyContinue tmpclaude-e41c-cwd
Remove-Item -Force -ErrorAction SilentlyContinue nul

# Supprimer le venv
Write-Host "Suppression de l'environnement virtuel Python..." -ForegroundColor Yellow
Remove-Item -Recurse -Force -ErrorAction SilentlyContinue venv

# Supprimer les scripts PowerShell backend
Write-Host "Suppression des scripts backend..." -ForegroundColor Yellow
Remove-Item -Force -ErrorAction SilentlyContinue start_api.ps1
Remove-Item -Force -ErrorAction SilentlyContinue test_agent.ps1
Remove-Item -Force -ErrorAction SilentlyContinue start_all.ps1

# Supprimer les documentations redondantes
Write-Host "Suppression des documentations redondantes..." -ForegroundColor Yellow
Remove-Item -Force -ErrorAction SilentlyContinue ARCHITECTURE.md
Remove-Item -Force -ErrorAction SilentlyContinue DEMARRAGE_IMMEDIAT.md
Remove-Item -Force -ErrorAction SilentlyContinue DEMARRAGE_RAPIDE.md
Remove-Item -Force -ErrorAction SilentlyContinue GUIDE_APPRENTISSAGE.md
Remove-Item -Force -ErrorAction SilentlyContinue GUIDE_HUGGINGFACE_COMPLET.md
Remove-Item -Force -ErrorAction SilentlyContinue GUIDE_VISUEL.md
Remove-Item -Force -ErrorAction SilentlyContinue HUGGINGFACE_INTEGRATION.md
Remove-Item -Force -ErrorAction SilentlyContinue INDEX.md
Remove-Item -Force -ErrorAction SilentlyContinue INTERFACE_CHAT.md
Remove-Item -Force -ErrorAction SilentlyContinue INTERFACE_PRETE.md
Remove-Item -Force -ErrorAction SilentlyContinue INTERFACE_REACT.md
Remove-Item -Force -ErrorAction SilentlyContinue LISEZ_MOI_DABORD.md
Remove-Item -Force -ErrorAction SilentlyContinue METHODOLOGIE.md
Remove-Item -Force -ErrorAction SilentlyContinue PRESENTATION.md
Remove-Item -Force -ErrorAction SilentlyContinue PROJET_COMPLET.md
Remove-Item -Force -ErrorAction SilentlyContinue PROJET_TERMINE.md
Remove-Item -Force -ErrorAction SilentlyContinue README_COMPLET.md
Remove-Item -Force -ErrorAction SilentlyContinue SETUP_COMPLET.md
Remove-Item -Force -ErrorAction SilentlyContinue VISUAL_GUIDE.md
Remove-Item -Force -ErrorAction SilentlyContinue DEMARRAGE_RAPIDE_REACT.md
Remove-Item -Force -ErrorAction SilentlyContinue ouvrir_chat.ps1
Remove-Item -Force -ErrorAction SilentlyContinue ouvrir_interface.ps1

Write-Host "`nNettoyage terminé !" -ForegroundColor Green
Write-Host "uvci-ai-agent contient maintenant uniquement :" -ForegroundColor Green
Write-Host "  - frontend/ (code React)" -ForegroundColor White
Write-Host "  - README.md (nouvelle documentation)" -ForegroundColor White
Write-Host "  - start_frontend.ps1 (script de démarrage)" -ForegroundColor White

Read-Host "`nAppuyez sur Entrée pour fermer"
