"""Kimlik doğrulama: PBKDF2 parola + HMAC imzalı kısa ömürlü token + giriş hız sınırı."""
import base64, hashlib, hmac, json, secrets, time
from collections import defaultdict
from fastapi import Header, HTTPException
from . import config as C

def hash_pw(pw: str, salt: str | None = None) -> tuple[str, str]:
    salt = salt or secrets.token_hex(16)
    return salt, hashlib.pbkdf2_hmac("sha256", pw.encode(), bytes.fromhex(salt), 200_000).hex()

def verify_pw(pw: str, salt: str, h: str) -> bool:
    return hmac.compare_digest(hash_pw(pw, salt)[1], h)

def _sig(body: str) -> str:
    return hmac.new(C.SECRET_KEY.encode(), body.encode(), hashlib.sha256).hexdigest()

def make_token(sub: str) -> str:
    body = base64.urlsafe_b64encode(json.dumps({"sub": sub, "exp": int(time.time()) + C.TOKEN_TTL_MIN * 60}).encode()).decode()
    return f"{body}.{_sig(body)}"

def read_token(tok: str) -> str | None:
    try:
        body, sig = tok.split(".", 1)
        if not hmac.compare_digest(sig, _sig(body)): return None
        d = json.loads(base64.urlsafe_b64decode(body))
        return d["sub"] if d["exp"] > time.time() else None
    except Exception:
        return None

def current_user(authorization: str = Header(default="")) -> str:
    u = read_token(authorization.removeprefix("Bearer ").strip()) if authorization else None
    if not u:
        raise HTTPException(401, {"code": "UNAUTH", "message": "Oturum geçersiz"})
    return u

_tries: dict[str, list[float]] = defaultdict(list)
def throttle(ip: str, limit: int = 5, window: int = 60):
    t = time.time()
    _tries[ip] = [x for x in _tries[ip] if t - x < window]
    if len(_tries[ip]) >= limit:
        raise HTTPException(429, {"code": "RATE", "message": "Çok fazla deneme, 1 dk bekleyin"})
    _tries[ip].append(t)
