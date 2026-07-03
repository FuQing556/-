@echo off
chcp 65001 >nul
echo =========================================
echo   AI农作物病虫害手机问诊系统
echo   Crop Pest & Disease Diagnosis System
echo =========================================
echo.

:: Check Python
python --version >nul 2>&1
if errorlevel 1 (
    echo [ERROR] Python not found! Please install Python 3.10+
    pause
    exit /b 1
)

:: Check Node.js
node --version >nul 2>&1
if errorlevel 1 (
    echo [ERROR] Node.js not found! Please install Node.js 18+
    pause
    exit /b 1
)

echo [1/3] Starting backend server...
start "Backend - AI Crop Diagnosis" cmd /c "cd /d %~dp0backend && python run.py"

:: Wait for backend to start
timeout /t 3 /nobreak >nul

echo [2/3] Starting frontend dev server...
start "Frontend - AI Crop Diagnosis" cmd /c "cd /d %~dp0frontend && npx vite --host 0.0.0.0 --port 5173"

timeout /t 3 /nobreak >nul

echo [3/3] Opening browser...
start http://localhost:5173

echo.
echo =========================================
echo   Backend API:  http://localhost:8000
echo   API Docs:     http://localhost:8000/docs
echo   Frontend:     http://localhost:5173
echo =========================================
echo.
echo Press any key to stop both servers...
pause >nul

:: Cleanup
taskkill /FI "WINDOWTITLE eq Backend - AI Crop Diagnosis*" /F >nul 2>&1
taskkill /FI "WINDOWTITLE eq Frontend - AI Crop Diagnosis*" /F >nul 2>&1
echo Servers stopped.
pause
