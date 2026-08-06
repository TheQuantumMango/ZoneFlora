@echo off
cd /d "%~dp0"

if not exist ".venv\Scripts\pythonw.exe" (
    echo First-time setup: creating a local Python environment...
    where python >nul 2>nul
    if errorlevel 1 (
        echo.
        echo Python was not found on this computer.
        echo Install Python 3.10 or newer from https://www.python.org/downloads/
        echo ^(be sure to check "Add python.exe to PATH" during install^),
        echo then double-click this file again.
        echo.
        pause
        exit /b 1
    )
    python -m venv .venv
    ".venv\Scripts\python.exe" -m pip install --quiet --upgrade pip
    ".venv\Scripts\python.exe" -m pip install --quiet -r requirements.txt
    echo Setup complete - launching...
)

start "" ".venv\Scripts\pythonw.exe" main.py
