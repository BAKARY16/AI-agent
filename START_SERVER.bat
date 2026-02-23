@echo off
REM Script de démarrage rapide pour UVCI AI Assistant (Windows)
REM Double-cliquez sur ce fichier pour démarrer le serveur

echo ==========================================
echo   UVCI AI Assistant - Demarrage
echo ==========================================
echo.

cd Server

echo [1/3] Verification de l'environnement...
if not exist ".env" (
    echo Fichier .env non trouve, creation depuis .env.example...
    copy .env.example .env
    echo.
    echo ATTENTION: Veuillez editer Server\.env et ajouter votre cle API Hugging Face
    echo Cle API disponible sur: https://huggingface.co/settings/tokens
    echo.
    pause
)

echo [2/3] Creation des dossiers...
if not exist "logs" mkdir logs
if not exist "data\interactions" mkdir data\interactions

echo [3/3] Demarrage du serveur...
echo.
echo Server demarre sur: http://localhost:8001
echo Documentation API: http://localhost:8001/docs
echo.
echo Appuyez sur Ctrl+C pour arreter le serveur
echo.
echo ==========================================
echo.

python -m uvicorn app.main:app --host 0.0.0.0 --port 8001 --reload

pause
