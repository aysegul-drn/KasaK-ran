import os, tempfile
_tmp = tempfile.mkdtemp()
os.environ.update(APP_ENV="dev", SECRET_KEY="test-secret-key", DATABASE_URL=f"sqlite:///{_tmp}/t.db", SFTP_MODE="local", NOTIFY_MODE="console")
import pytest
from fastapi.testclient import TestClient
from app import config as C
from pathlib import Path
C.LOCAL_REMOTE_DIR = Path(_tmp) / "sftp"; C.EXPORT_DIR = Path(_tmp) / "exp"
from app.main import app

@pytest.fixture(scope="session")
def client():
    with TestClient(app) as c:
        tk = c.post("/api/auth/login", json={"username": "admin", "password": "Admin!2026"}).json()["token"]
        c.headers["Authorization"] = f"Bearer {tk}"
        yield c

def last_otp(client):
    import re
    n = client.get("/api/notifications?after=0").json()
    return re.search(r"(\d{6})", [x for x in n if x["level"] == "otp"][-1]["body"]).group(1)
