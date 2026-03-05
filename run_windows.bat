@echo off
echo.
echo  ========================================
echo    HackTrack AI - Starting...
echo  ========================================
echo.

cd /d "%~dp0"
echo  Running from: %cd%
echo.

IF NOT EXIST "app.py" (
    echo  ERROR: app.py not found in %cd%
    pause
    exit /b 1
)

REM Kill ALL existing streamlit and python processes on port 8501
echo  Stopping any running instances...
for /f "tokens=5" %%a in ('netstat -aon ^| findstr ":8501"') do (
    taskkill /F /PID %%a >nul 2>&1
)

REM Also kill any lingering streamlit processes
taskkill /F /IM "streamlit.exe" >nul 2>&1

REM Clear Streamlit cache
echo  Clearing cache...
if exist "%USERPROFILE%\.streamlit\cache" rmdir /s /q "%USERPROFILE%\.streamlit\cache" >nul 2>&1
if exist ".streamlit" rmdir /s /q ".streamlit" >nul 2>&1
if exist "__pycache__" rmdir /s /q "__pycache__" >nul 2>&1

REM Delete old database so fresh seed runs
if exist "hacktrack.db" (
    echo  Refreshing database...
    del "hacktrack.db"
)

timeout /t 2 /nobreak >nul

echo.
echo  Launching at http://localhost:8501
echo  Browser will open automatically...
echo.

python -m streamlit run app.py --server.port 8501 --server.headless false

pause
