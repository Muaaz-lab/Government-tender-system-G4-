@echo off
title GovTender Priority System
echo ==========================================
echo   GovTender Priority System - Web UI
echo ==========================================
echo.
echo Installing dependencies (if needed)...
pip install flask

echo.
echo Starting web server...
echo The application will open in your default browser.
echo.

:: Open browser in the background
start http://127.0.0.1:5000

:: Run the server
python app.py

pause
