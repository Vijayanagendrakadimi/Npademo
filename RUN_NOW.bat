@echo off
cls
echo ========================================
echo   NPA AI CHATBOT - INSTANT START
echo   No API Key Required!
echo ========================================
echo.
echo Starting services...
echo.

REM Start Backend
echo [1/3] Starting Backend...
start "NPA Backend" cmd /k "cd /d %~dp0backend && venv\Scripts\python.exe -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000"
timeout /t 3 /nobreak >nul

REM Start ERP Mock
echo [2/3] Starting ERP Mock...
start "NPA ERP Mock" cmd /k "cd /d %~dp0erp-mock && venv\Scripts\python.exe app.py"
timeout /t 3 /nobreak >nul

REM Start Frontend
echo [3/3] Starting Frontend...
start "NPA Frontend" cmd /k "cd /d %~dp0frontend && npm run dev"
timeout /t 5 /nobreak >nul

echo.
echo ========================================
echo   ALL SERVICES STARTED!
echo ========================================
echo.
echo   Backend:  http://localhost:8000
echo   ERP Mock: http://localhost:5001
echo   Frontend: http://localhost:3001
echo.
echo Opening browser in 3 seconds...
timeout /t 3 /nobreak >nul

start http://localhost:3001

echo.
echo ========================================
echo   CHATBOT IS RUNNING!
echo ========================================
echo.
echo The chatbot uses a simple rule-based system
echo (no AI API required for demo).
echo.
echo Try asking:
echo   - "What is NPA?"
echo   - "Tell me about services"
echo   - "I want to apply for a permit"
echo   - "How can I contact NPA?"
echo.
echo Close the 3 command windows to stop.
echo.
pause
