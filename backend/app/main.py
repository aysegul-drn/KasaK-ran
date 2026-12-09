import asyncio
from contextlib import asynccontextmanager
from pathlib import Path
from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.middleware.gzip import GZipMiddleware
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from . import config as C, seed, transfer
from .api import r as api_router
from .database import SessionLocal
from .models import init_db
from .services.sftp import remote

def _sweep():
    try: remote.purge_expired(C.FILE_TTL_MINUTES)
    except Exception as e: print("purge hatası:", type(e).__name__)
    with SessionLocal() as db: transfer.expire_stale(db)

async def _loop():
    while True:
        await asyncio.to_thread(_sweep)
        await asyncio.sleep(30)

@asynccontextmanager
async def lifespan(_):
    init_db()
    with SessionLocal() as db: seed.seed(db)
    task = asyncio.create_task(_loop())
    print(f"\n  ► Uygulama hazır:  http://localhost:8000   (kullanıcı: {C.ADMIN_USER})\n")
    yield
    task.cancel()

app = FastAPI(title="Muhasebe Veri Aktarım", lifespan=lifespan, docs_url="/docs" if C.APP_ENV == "dev" else None, redoc_url=None, openapi_url="/openapi.json" if C.APP_ENV == "dev" else None)
app.add_middleware(GZipMiddleware, minimum_size=800)
app.add_middleware(CORSMiddleware, allow_origins=C.CORS_ORIGINS, allow_methods=["GET", "POST"], allow_headers=["Authorization", "Content-Type"])

@app.middleware("http")
async def sec_headers(req: Request, call_next):
    res = await call_next(req)
    res.headers.update({"X-Content-Type-Options": "nosniff", "X-Frame-Options": "DENY", "Referrer-Policy": "no-referrer",
                        "Cache-Control": "no-store" if req.url.path.startswith("/api") else res.headers.get("Cache-Control", "public, max-age=300")})
    return res

app.include_router(api_router)

DIST = C.BASE.parent / "frontend" / "dist"
if DIST.exists():
    app.mount("/assets", StaticFiles(directory=DIST / "assets"), name="assets")
    @app.get("/{path:path}", include_in_schema=False)
    def spa(path: str):
        f = (DIST / path).resolve()
        return FileResponse(f if path and DIST.resolve() in f.parents and f.is_file() else DIST / "index.html")
