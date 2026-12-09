"""Tüm ayarlar tek yerde. .env okunur; yoksa güvenli varsayılanlar."""
import os, secrets
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
_f = BASE / ".env"
if _f.exists():
    for line in _f.read_text(encoding="utf-8").splitlines():
        line = line.split("#", 1)[0].strip()
        if "=" in line:
            k, v = line.split("=", 1)
            os.environ.setdefault(k.strip(), v.strip())

def _i(k, d): return int(os.environ.get(k, d))
def _s(k, d=""): return os.environ.get(k, d)

APP_ENV = _s("APP_ENV", "dev")
SECRET_KEY = _s("SECRET_KEY")
if not SECRET_KEY or SECRET_KEY == "CHANGE_ME":
    if APP_ENV == "prod":
        raise SystemExit("SECRET_KEY ayarlanmadan prod başlatılamaz.")
    SECRET_KEY = secrets.token_hex(32)          # dev: geçici anahtar

ADMIN_USER = _s("ADMIN_USER", "admin")
ADMIN_PASSWORD = _s("ADMIN_PASSWORD", "Admin!2026")

(BASE / "data").mkdir(exist_ok=True)
DATABASE_URL = _s("DATABASE_URL", f"sqlite:///{(BASE / 'data' / 'muhasebe.db').as_posix()}")

SFTP_MODE = _s("SFTP_MODE", "local")
SFTP_HOST, SFTP_PORT = _s("SFTP_HOST"), _i("SFTP_PORT", 22)
SFTP_USER, SFTP_PASSWORD, SFTP_KEY_FILE = _s("SFTP_USER"), _s("SFTP_PASSWORD"), _s("SFTP_KEY_FILE")
SFTP_REMOTE_DIR = _s("SFTP_REMOTE_DIR", "/upload/muhasebe")
SFTP_HOST_KEY_POLICY = _s("SFTP_HOST_KEY_POLICY", "reject")
LOCAL_REMOTE_DIR = BASE / "storage" / "sftp_sim"
EXPORT_DIR = BASE / "storage" / "exports"

NOTIFY_MODE = _s("NOTIFY_MODE", "console")
TELEGRAM_BOT_TOKEN, TELEGRAM_CHAT_ID = _s("TELEGRAM_BOT_TOKEN"), _s("TELEGRAM_CHAT_ID")

FILE_TTL_MINUTES = _i("FILE_TTL_MINUTES", 10)
OTP_TTL_SECONDS = _i("OTP_TTL_SECONDS", 120)
MAX_ATTEMPTS = _i("MAX_ATTEMPTS", 3)
LOCK_MINUTES = _i("LOCK_MINUTES", 15)
TOKEN_TTL_MIN = 60
CORS_ORIGINS = [o.strip() for o in _s("CORS_ORIGINS", "http://localhost:5173").split(",") if o.strip()]
