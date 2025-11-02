@echo off
echo ========================================
echo NPA AI Chatbot - Setup and Run
echo ========================================
echo.

REM Check if virtual environments exist
if not exist "backend\venv" (
    echo Creating backend virtual environment...
    cd backend
    python -m venv venv
    cd ..
)

if not exist "erp-mock\venv" (
    echo Creating ERP mock virtual environment...
    cd erp-mock
    python -m venv venv
    cd ..
)

REM Check if .env exists
if not exist "backend\.env" (
    echo WARNING: backend\.env not found!
    echo Please copy backend\.env.example to backend\.env
    echo and add your OpenAI API key
    pause
    exit /b 1
)

REM Install backend dependencies
echo.
echo Installing backend dependencies...
cd backend
call venv\Scripts\activate.bat
pip install -r requirements.txt
if errorlevel 1 (
    echo ERROR: Failed to install backend dependencies
    pause
    exit /b 1
)

REM Check if knowledge base exists
if not exist "data\scraped_data.json" (
    echo.
    echo Creating knowledge base...
    python ingestion\crawler.py
    if errorlevel 1 (
        echo ERROR: Failed to create knowledge base
        pause
        exit /b 1
    )
)

if not exist "data\faiss_index" (
    echo.
    echo Building vector database...
    python ingestion\vectorize.py
    if errorlevel 1 (
        echo ERROR: Failed to build vector database
        pause
        exit /b 1
    )
)

cd ..

REM Install ERP mock dependencies
echo.
echo Installing ERP mock dependencies...
cd erp-mock
call venv\Scripts\activate.bat
pip install -r requirements.txt
if errorlevel 1 (
    echo ERROR: Failed to install ERP mock dependencies
    pause
    exit /b 1
)
cd ..

REM Install frontend dependencies
echo.
echo Installing frontend dependencies...
cd frontend
if not exist "node_modules" (
    call npm install
    if errorlevel 1 (
        echo ERROR: Failed to install frontend dependencies
        pause
        exit /b 1
    )
)
cd ..

echo.
echo ========================================
echo Setup Complete! Starting services...
echo ========================================
echo.

REM Start all services
start "NPA Backend" cmd /k "cd backend && venv\Scripts\activate.bat && python -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000"
timeout /t 3 /nobreak >nul

start "NPA ERP Mock" cmd /k "cd erp-mock && venv\Scripts\activate.bat && python app.py"
timeout /t 3 /nobreak >nul

start "NPA Frontend" cmd /k "cd frontend && npm run dev"
timeout /t 3 /nobreak >nul

echo.
echo ========================================
echo All services started!
echo ========================================
echo.
echo Backend:  http://localhost:8000
echo ERP Mock: http://localhost:5001
echo Frontend: http://localhost:3000
echo.
echo Open your browser to: http://localhost:3000
echo.
echo Press any key to exit (services will keep running)
pause >nul
