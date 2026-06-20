@echo off
REM Quick setup for MAJOR PROJECTLABMENTIX
set PROJECT_DIR=%~dp0
cd /d "%PROJECT_DIR%"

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

REM Open demo UI (optional)
start "" "%PROJECT_DIR%demo_project\index.html"

echo Setup complete. Press any key to exit...
pause >nul
