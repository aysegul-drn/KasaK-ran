"""FAZ 2 - Delta Sync: yalnızca yeni/değişen kayıtlar (is_transferred=0 VEYA updated_at > son başarılı aktarım)."""
from sqlalchemy import func, or_, select, update
from sqlalchemy.orm import Session, selectinload
from ..models import Cari, Fatura, Transfer, YevmiyeFisi

def last_sync(db: Session):
    return db.scalar(select(func.max(Transfer.completed_at)).where(Transfer.status == "COMPLETED"))

def _cond(M, ls):
    return or_(M.is_transferred == 0, M.updated_at > ls) if ls else (M.is_transferred == 0)

def get_delta(db: Session) -> dict:
    ls = last_sync(db)
    cariler = db.scalars(select(Cari).where(_cond(Cari, ls)).order_by(Cari.id)).all()
    faturalar = db.scalars(select(Fatura).options(selectinload(Fatura.cari)).where(_cond(Fatura, ls)).order_by(Fatura.id)).all()
    fisler = db.scalars(select(YevmiyeFisi).where(_cond(YevmiyeFisi, ls)).order_by(YevmiyeFisi.id)).all()
    return {
        "v": 1,
        "cariler": [{"id": c.id, "kod": c.kod, "unvan": c.unvan, "vergi_no": c.vergi_no} for c in cariler],
        "faturalar": [{"id": f.id, "fatura_no": f.fatura_no, "cari_kod": f.cari.kod, "tarih": f.tarih.isoformat(),
                       "ara_toplam": str(f.ara_toplam), "kdv": str(f.kdv), "toplam": str(f.toplam)} for f in faturalar],
        "fisler": [{"id": s.id, "fis_no": s.fis_no, "tarih": s.tarih.isoformat(), "aciklama": s.aciklama,
                    "satirlar": [{"hesap_kodu": r.hesap_kodu, "aciklama": r.aciklama, "borc": str(r.borc), "alacak": str(r.alacak)}
                                 for r in s.satirlar]} for s in fisler],
    }

def count(payload: dict) -> int:
    return len(payload["cariler"]) + len(payload["faturalar"]) + len(payload["fisler"])

def mark_transferred(db: Session, payload: dict) -> None:
    """updated_at'e dokunmadan işaretler (onupdate'i bilinçli olarak ezer)."""
    for M, key in ((Cari, "cariler"), (Fatura, "faturalar"), (YevmiyeFisi, "fisler")):
        ids = [r["id"] for r in payload[key]]
        if ids:
            db.execute(update(M).where(M.id.in_(ids)).values(is_transferred=1, updated_at=M.updated_at))
