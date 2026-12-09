@echo off
cd /d "%~dp0"
where python >nul 2>nul || (echo Python 3.10+ gerekli & pause & exit /b 1)
if not exist .venv python -m venv .venv
call .venv\Scripts\activate.bat
pip install -q -r backend\requirements.txt
python backend\setup_env.py
if not exist frontend\dist (
  where npm >nul 2>nul || (echo Node.js 18+ gerekli & pause & exit /b 1)
  pushd frontend & call npm install --no-audit --no-fund & call npm run build & popd
)
echo Giris: admin / Admin!2026
cd backend
python -m uvicorn app.main:app --host 0.0.0.0 --port 8000
