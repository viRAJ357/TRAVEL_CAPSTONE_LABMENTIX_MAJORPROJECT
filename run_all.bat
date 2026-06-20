@echo off
REM Full project launch script
set PROJECT_DIR=%~dp0
cd /d "%PROJECT_DIR%"

REM Ensure clean venv
if exist venv rmdir /s /q venv
REM Create virtual environment if not exists
if not exist venv (
    python -m venv venv
)
call venv\Scripts\activate

REM Upgrade pip and install dependencies
python -m pip install --upgrade pip
pip install -r requirements.txt

REM Run analysis script
python analysis.py

REM Start HTTP server for report (background)
start "" cmd /c "python -m http.server 8000"

REM Open report in default browser
start "" "http://localhost:8000/travel_capstone/report.html"

REM Open demo UI
start "" "%PROJECT_DIR%demo_project\index.html"

echo Project launched. Press any key to exit...
pause >nul
