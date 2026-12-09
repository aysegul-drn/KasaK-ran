#!/usr/bin/env bash
# Tek komut: kurulum + derleme + çalıştırma  ->  http://localhost:8000
set -e; cd "$(dirname "$0")"
PY=$(command -v python3 || command -v python) || { echo "Python 3.10+ gerekli"; exit 1; }
[ -d .venv ] || $PY -m venv .venv
. .venv/bin/activate
pip install -q -r backend/requirements.txt
python backend/setup_env.py
if [ ! -d frontend/dist ]; then
  command -v npm >/dev/null || { echo "Node.js 18+ gerekli (npm bulunamadı)"; exit 1; }
  (cd frontend && npm install --no-audit --no-fund && npm run build)
fi
echo "Giriş: admin / Admin!2026   (backend/.env içinden değiştirilebilir)"
cd backend && exec python -m uvicorn app.main:app --host 0.0.0.0 --port 8000
