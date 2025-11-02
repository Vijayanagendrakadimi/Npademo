@echo off
echo ========================================
echo Starting NPA AI Chatbot
echo ========================================
echo.

REM Check if .env exists
if not exist "backend\.env" (
    echo ERROR: backend\.env not found!
    echo Please run quick_setup.bat first
    pause
    exit /b 1
)

REM Check if knowledge base exists
if not exist "backend\data\faiss_index" (
    echo ERROR: Knowledge base not found!
    echo Please run quick_setup.bat first
    pause
    exit /b 1
)

echo Starting Backend (Port 8000)...
start "NPA Backend" cmd /k "cd /d %~dp0backend && venv\Scripts\activate.bat && python -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000"

timeout /t 3 /nobreak >nul

echo Starting ERP Mock (Port 5001)...
start "NPA ERP Mock" cmd /k "cd /d %~dp0erp-mock && venv\Scripts\activate.bat && python app.py"

timeout /t 3 /nobreak >nul

echo Starting Frontend (Port 3000)...
start "NPA Frontend" cmd /k "cd /d %~dp0frontend && npm run dev"

timeout /t 5 /nobreak >nul

echo.
echo ========================================
echo All services started!
echo ========================================
echo.
echo Backend:  http://localhost:8000
echo ERP Mock: http://localhost:5001
echo Frontend: http://localhost:3000
echo.
echo Opening browser...
start http://localhost:3000

echo.
echo Services are running in separate windows.
echo Close those windows to stop the services.
echo.
pause
