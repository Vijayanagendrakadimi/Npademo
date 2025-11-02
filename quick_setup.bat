@echo off
echo ========================================
echo NPA AI Chatbot - Quick Setup
echo ========================================
echo.

REM Create backend virtual environment
echo [1/6] Creating backend virtual environment...
cd backend
if not exist "venv" (
    python -m venv venv
)
call venv\Scripts\activate.bat
pip install -r requirements.txt
cd ..

REM Create ERP mock virtual environment
echo.
echo [2/6] Creating ERP mock virtual environment...
cd erp-mock
if not exist "venv" (
    python -m venv venv
)
call venv\Scripts\activate.bat
pip install -r requirements.txt
cd ..

REM Install frontend dependencies
echo.
echo [3/6] Installing frontend dependencies...
cd frontend
call npm install
cd ..

REM Create .env if it doesn't exist
echo.
echo [4/6] Checking configuration...
if not exist "backend\.env" (
    copy "backend\.env.example" "backend\.env"
    echo.
    echo IMPORTANT: Please edit backend\.env and add your OpenAI API key!
    echo Opening .env file...
    timeout /t 2 /nobreak >nul
    notepad "backend\.env"
    echo.
    echo After adding your API key, press any key to continue...
    pause >nul
)

REM Create knowledge base
echo.
echo [5/6] Creating knowledge base...
cd backend
call venv\Scripts\activate.bat
python ingestion\crawler.py
cd ..

REM Build vector database
echo.
echo [6/6] Building vector database...
cd backend
call venv\Scripts\activate.bat
python ingestion\vectorize.py
cd ..

echo.
echo ========================================
echo Setup Complete!
echo ========================================
echo.
echo To start the application, run:
echo     run_app.bat
echo.
pause
