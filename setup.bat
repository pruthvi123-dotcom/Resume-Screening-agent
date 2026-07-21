@echo off
REM Quick setup script for Resume Screening Agent - Windows batch

echo.
echo ==========================================
echo Resume Screening Agent - Setup Script
echo ==========================================
echo.

REM Check Python
echo Checking Python...
python --version

REM Install dependencies
echo.
echo Installing dependencies...
pip install -r requirements.txt

REM Create .env file if it doesn't exist
if not exist .env (
    echo.
    echo Creating .env file template...
    copy .env.example .env
    echo Edit .env and add your ANTHROPIC_API_KEY
)

echo.
echo ==========================================
echo Setup complete!
echo.
echo NEXT STEPS:
echo 1. Edit .env and add your ANTHROPIC_API_KEY
echo    (Get free key from https://console.anthropic.com)
echo.
echo 2. Run the demo:
echo    python demo.py
echo.
echo 3. Or run directly:
echo    python src\agent.py
echo.
echo ==========================================
pause
