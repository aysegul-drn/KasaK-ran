"""FAZ 3 - Token/bant dostu paket: Minified JSON + GZIP (deterministik) + SHA-256."""
import gzip, hashlib, hmac, io, json

MAX_UNPACKED = 50 * 1024 * 1024  # zip-bomb koruması

def pack(payload: dict) -> tuple[bytes, str]:
    raw = json.dumps(payload, separators=(",", ":"), ensure_ascii=False, sort_keys=True).encode("utf-8")
    gz = gzip.compress(raw, compresslevel=9, mtime=0)
    return gz, hashlib.sha256(gz).hexdigest()

def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()

class HashMismatch(Exception):
    pass

def unpack(gz: bytes, expected_sha: str) -> dict:
    if not hmac.compare_digest(sha256(gz), expected_sha):
        raise HashMismatch("SHA-256 özeti eşleşmiyor: paket bozulmuş veya değiştirilmiş.")
    with gzip.GzipFile(fileobj=io.BytesIO(gz)) as f:
        raw = f.read(MAX_UNPACKED + 1)
    if len(raw) > MAX_UNPACKED:
        raise ValueError("Paket çok büyük.")
    return json.loads(raw)
