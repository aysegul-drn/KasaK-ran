"""FAZ 1 - Muhasebe tabloları + sistem tabloları. Para alanları Numeric (float YASAK)."""
from datetime import date, datetime
from decimal import Decimal
from sqlalchemy import (Boolean, Date, DateTime, ForeignKey, Index, Integer, Numeric, String, Text, event, text)
from sqlalchemy.orm import Mapped, mapped_column, relationship
from .database import Base, engine

def now() -> datetime:
    return datetime.utcnow()

class Cari(Base):
    __tablename__ = "cari"
    id: Mapped[int] = mapped_column(primary_key=True)
    kod: Mapped[str] = mapped_column(String(20), unique=True)
    unvan: Mapped[str] = mapped_column(String(200))
    vergi_no: Mapped[str | None] = mapped_column(String(11))
    is_transferred: Mapped[int] = mapped_column(Integer, default=0)
    updated_at: Mapped[datetime] = mapped_column(DateTime, default=now, onupdate=now)
    __table_args__ = (Index("ix_cari_delta", "is_transferred", "updated_at"),)

class Fatura(Base):
    __tablename__ = "fatura"
    id: Mapped[int] = mapped_column(primary_key=True)
    fatura_no: Mapped[str] = mapped_column(String(30), unique=True)
    cari_id: Mapped[int] = mapped_column(ForeignKey("cari.id"))
    tarih: Mapped[date] = mapped_column(Date)
    ara_toplam: Mapped[Decimal] = mapped_column(Numeric(14, 2))
    kdv: Mapped[Decimal] = mapped_column(Numeric(14, 2))
    toplam: Mapped[Decimal] = mapped_column(Numeric(14, 2))
    is_transferred: Mapped[int] = mapped_column(Integer, default=0)
    updated_at: Mapped[datetime] = mapped_column(DateTime, default=now, onupdate=now)
    cari: Mapped[Cari] = relationship()
    __table_args__ = (Index("ix_fatura_delta", "is_transferred", "updated_at"),)

class YevmiyeFisi(Base):
    __tablename__ = "yevmiye_fisi"
    id: Mapped[int] = mapped_column(primary_key=True)
    fis_no: Mapped[str] = mapped_column(String(30), unique=True)
    tarih: Mapped[date] = mapped_column(Date)
    aciklama: Mapped[str] = mapped_column(String(250), default="")
    is_transferred: Mapped[int] = mapped_column(Integer, default=0)
    updated_at: Mapped[datetime] = mapped_column(DateTime, default=now, onupdate=now)
    satirlar: Mapped[list["YevmiyeSatir"]] = relationship(cascade="all, delete-orphan", lazy="selectin")
    __table_args__ = (Index("ix_fis_delta", "is_transferred", "updated_at"),)

class YevmiyeSatir(Base):
    __tablename__ = "yevmiye_satir"
    id: Mapped[int] = mapped_column(primary_key=True)
    fis_id: Mapped[int] = mapped_column(ForeignKey("yevmiye_fisi.id"), index=True)
    hesap_kodu: Mapped[str] = mapped_column(String(20))
    aciklama: Mapped[str] = mapped_column(String(250), default="")
    borc: Mapped[Decimal] = mapped_column(Numeric(14, 2), default=0)
    alacak: Mapped[Decimal] = mapped_column(Numeric(14, 2), default=0)

# ---------------- sistem tabloları ----------------
class User(Base):
    __tablename__ = "users"
    id: Mapped[int] = mapped_column(primary_key=True)
    username: Mapped[str] = mapped_column(String(50), unique=True)
    salt: Mapped[str] = mapped_column(String(64))
    pw_hash: Mapped[str] = mapped_column(String(128))

class Transfer(Base):
    __tablename__ = "transfers"
    id: Mapped[str] = mapped_column(String(36), primary_key=True)
    user: Mapped[str] = mapped_column(String(50), index=True)
    ip: Mapped[str] = mapped_column(String(64), default="")
    status: Mapped[str] = mapped_column(String(20), index=True)  # OTP1_PENDING|OTP2_PENDING|COMPLETED|FAILED|LOCKED|EXPIRED|REJECTED
    record_count: Mapped[int] = mapped_column(Integer, default=0)
    sha256: Mapped[str] = mapped_column(String(64), default="")
    remote_name: Mapped[str] = mapped_column(String(80), default="")
    excel_file: Mapped[str] = mapped_column(String(120), default="")
    failed_attempts: Mapped[int] = mapped_column(Integer, default=0)
    locked_until: Mapped[datetime | None] = mapped_column(DateTime)
    expires_at: Mapped[datetime | None] = mapped_column(DateTime)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=now)
    completed_at: Mapped[datetime | None] = mapped_column(DateTime)
    error: Mapped[str] = mapped_column(Text, default="")

class OtpCode(Base):
    __tablename__ = "otp_codes"
    id: Mapped[int] = mapped_column(primary_key=True)
    transfer_id: Mapped[str] = mapped_column(ForeignKey("transfers.id"), index=True)
    stage: Mapped[int] = mapped_column(Integer)
    code_hash: Mapped[str] = mapped_column(String(64))   # düz kod ASLA saklanmaz
    expires_at: Mapped[datetime] = mapped_column(DateTime)
    used: Mapped[bool] = mapped_column(Boolean, default=False)

class AuditLog(Base):
    """Değiştirilemez: hash zinciri + ORM engeli + DB trigger."""
    __tablename__ = "audit_log"
    id: Mapped[int] = mapped_column(primary_key=True)
    ts: Mapped[datetime] = mapped_column(DateTime, default=now)
    user: Mapped[str] = mapped_column(String(50))
    ip: Mapped[str] = mapped_column(String(64))
    action: Mapped[str] = mapped_column(String(40))
    transfer_id: Mapped[str] = mapped_column(String(36), default="")
    detail: Mapped[str] = mapped_column(Text, default="")
    prev_hash: Mapped[str] = mapped_column(String(64))
    hash: Mapped[str] = mapped_column(String(64))

@event.listens_for(AuditLog, "before_update")
@event.listens_for(AuditLog, "before_delete")
def _audit_immutable(*_):
    raise RuntimeError("AuditLog değiştirilemez / silinemez.")

class Notification(Base):
    __tablename__ = "notifications"
    id: Mapped[int] = mapped_column(primary_key=True)
    ts: Mapped[datetime] = mapped_column(DateTime, default=now)
    level: Mapped[str] = mapped_column(String(10), default="info")  # info|success|danger|otp
    title: Mapped[str] = mapped_column(String(120))
    body: Mapped[str] = mapped_column(Text)

class PhaseProgress(Base):
    __tablename__ = "phase_progress"
    phase: Mapped[int] = mapped_column(primary_key=True)
    done: Mapped[bool] = mapped_column(Boolean, default=False)
    done_at: Mapped[datetime | None] = mapped_column(DateTime)

def init_db():
    Base.metadata.create_all(engine)
    with engine.begin() as c:   # DB seviyesinde audit koruması
        try:
            if engine.dialect.name == "sqlite":
                c.execute(text("CREATE TRIGGER IF NOT EXISTS audit_no_upd BEFORE UPDATE ON audit_log BEGIN SELECT RAISE(ABORT,'audit immutable'); END"))
                c.execute(text("CREATE TRIGGER IF NOT EXISTS audit_no_del BEFORE DELETE ON audit_log BEGIN SELECT RAISE(ABORT,'audit immutable'); END"))
            elif engine.dialect.name == "mysql":
                for n, ev in (("audit_no_upd", "UPDATE"), ("audit_no_del", "DELETE")):
                    c.execute(text(f"DROP TRIGGER IF EXISTS {n}"))
                    c.execute(text(f"CREATE TRIGGER {n} BEFORE {ev} ON audit_log FOR EACH ROW SIGNAL SQLSTATE '45000' SET MESSAGE_TEXT='audit immutable'"))
        except Exception as e:  # trigger yetkisi yoksa ORM koruması yine aktif
            print("Uyarı: audit trigger kurulamadı:", e)
