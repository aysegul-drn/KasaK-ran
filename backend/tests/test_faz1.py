"""FAZ 1 doğrulama testleri: tablolar, Numeric(14,2), delta indeksleri, .env ve rastgele SECRET_KEY."""
import os
import subprocess
import sys
from pathlib import Path
from sqlalchemy import Numeric, inspect
from app import config as C
from app.database import Base, engine
from app.models import Fatura, YevmiyeSatir, init_db


def test_faz1_tables_indexes_and_numeric():
    init_db()
    insp = inspect(engine)
    tables = set(insp.get_table_names())
    expected = {
        "cari", "fatura", "yevmiye_fisi", "yevmiye_satir",
        "users", "transfers", "otp_codes", "audit_log", "notifications", "phase_progress",
    }
    assert expected.issubset(tables)

    for tbl, idx in (("cari", "ix_cari_delta"), ("fatura", "ix_fatura_delta"), ("yevmiye_fisi", "ix_fis_delta")):
        assert idx in {i["name"] for i in insp.get_indexes(tbl)}

    money_cols = (
        Fatura.__table__.c.ara_toplam,
        Fatura.__table__.c.kdv,
        Fatura.__table__.c.toplam,
        YevmiyeSatir.__table__.c.borc,
        YevmiyeSatir.__table__.c.alacak,
    )
    for col in money_cols:
        assert isinstance(col.type, Numeric)
        assert col.type.precision == 14 and col.type.scale == 2


def test_faz1_env_and_random_secret_key(tmp_path):
    backend_dir = Path(__file__).resolve().parent.parent
    assert (backend_dir / ".env.example").exists()
    assert C.SECRET_KEY and C.SECRET_KEY != "CHANGE_ME"

    # setup_env.py gecici klasorde rastgele SECRET_KEY uretir
    (tmp_path / ".env.example").write_text((backend_dir / ".env.example").read_text(encoding="utf-8"), encoding="utf-8")
    (tmp_path / "setup_env.py").write_text((backend_dir / "setup_env.py").read_text(encoding="utf-8"), encoding="utf-8")
    r = subprocess.run([sys.executable, str(tmp_path / "setup_env.py")], check=True, capture_output=True, text=True)
    assert r.returncode == 0
    lines = dict(
        line.split("#", 1)[0].strip().split("=", 1)
        for line in (tmp_path / ".env").read_text(encoding="utf-8").splitlines()
        if "=" in line.split("#", 1)[0]
    )
    key = lines["SECRET_KEY"].strip()
    assert key != "CHANGE_ME" and len(key) == 64

    # APP_ENV=prod iken varsayilan SECRET_KEY reddedilir
    env = {k: v for k, v in os.environ.items() if k not in ("APP_ENV", "SECRET_KEY")}
    env.update(APP_ENV="prod", SECRET_KEY="CHANGE_ME")
    prod = subprocess.run(
        [sys.executable, "-c", "import app.config"],
        cwd=str(backend_dir),
        env=env,
        capture_output=True,
        text=True,
    )
    assert prod.returncode != 0
