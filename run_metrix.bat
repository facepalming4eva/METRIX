@echo off
setlocal
cd /d "%~dp0"

if not exist ".venv\Scripts\python.exe" (
    echo Creating METRIX virtual environment...
    py -m venv .venv
    if errorlevel 1 goto :error
)

call ".venv\Scripts\activate.bat"
if errorlevel 1 goto :error

echo Installing / updating METRIX dependencies...
python -m pip install --upgrade pip
if errorlevel 1 goto :error
python -m pip install -r requirements.txt
if errorlevel 1 goto :error

echo Starting METRIX. Keep this window open while using the app.
python -m streamlit run app.py
if errorlevel 1 goto :error

goto :eof

:error
echo.
echo METRIX could not start. Read the error above, then check README.md.
pause
exit /b 1
