@echo off
echo ============================================
echo   CRYPTOTRACKER - MENU PRINCIPAL
echo ============================================
echo.
echo 1. Lancer l'application web (Flask)
echo 2. Collecter les prix manuellement
echo 3. Verifier les alertes
echo 4. Lancer le systeme automatise
echo 5. Generer les graphiques
echo 6. Lancer les tests
echo 7. Quitter
echo.
set /p choice="Votre choix (1-7): "

if "%choice%"=="1" python app.py
if "%choice%"=="2" python fetch_prices.py
if "%choice%"=="3" python alerts.py
if "%choice%"=="4" python scheduler.py
if "%choice%"=="5" python plotting.py
if "%choice%"=="6" python -m unittest discover tests
if "%choice%"=="7" exit

pause