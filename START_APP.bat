@echo off
setlocal
cd /d "%~dp0"
if not exist ".venv\Scripts\python.exe" (
  echo [1/3] Creating Python virtual environment...
  py -3 -m venv .venv
  if errorlevel 1 goto :python_error
)
echo [2/3] Installing project dependencies (first run may take a few minutes)...
.venv\Scripts\python.exe -m pip install -r requirements.txt
if errorlevel 1 goto :install_error
echo [3/3] Starting the Streamlit application...
.venv\Scripts\python.exe -m streamlit run app.py
goto :end
:python_error
echo Python 3 was not found. Install Python 3.10 or newer and enable the Python launcher.
pause
goto :end
:install_error
echo Dependency installation failed. Check your internet connection and Python installation.
pause
:end
endlocal
