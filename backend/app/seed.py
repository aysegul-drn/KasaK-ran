"""Demo verisi (yalnızca boş DB'de). Delta Sync'in çalışması için is_transferred=0 gelir."""
import random
from datetime import date, timedelta
from decimal import Decimal
from sqlalchemy import func, select
from sqlalchemy.orm import Session
from . import config as C
from .models import Cari, Fatura, User, YevmiyeFisi, YevmiyeSatir
from .security import hash_pw

def ensure_admin(db: Session):
    if not db.scalar(select(User).where(User.username == C.ADMIN_USER)):
        s, h = hash_pw(C.ADMIN_PASSWORD)
        db.add(User(username=C.ADMIN_USER, salt=s, pw_hash=h)); db.commit()

def add_demo(db: Session, n_cari=3, n_fat=4, n_fis=3):
    r = random.Random()
    base = (db.scalar(select(func.max(Cari.id))) or 0)
    cs = [Cari(kod=f"C{base+i+1:04d}", unvan=f"{r.choice(['Anadolu','Karadeniz','Bartın','Ege','Marmara'])} {r.choice(['Ticaret','Gıda','Yapı','Tekstil'])} A.Ş.",
               vergi_no=str(r.randint(10**9, 10**10-1))) for i in range(n_cari)]
    db.add_all(cs); db.flush()
    fb = (db.scalar(select(func.max(Fatura.id))) or 0)
    for i in range(n_fat):
        ara = Decimal(r.randint(1000, 90000)); kdv = (ara * Decimal("0.20")).quantize(Decimal("0.01"))
        db.add(Fatura(fatura_no=f"FT{fb+i+1:06d}", cari_id=r.choice(cs).id, tarih=date.today() - timedelta(days=r.randint(0, 30)),
                      ara_toplam=ara, kdv=kdv, toplam=ara + kdv))
    sb = (db.scalar(select(func.max(YevmiyeFisi.id))) or 0)
    for i in range(n_fis):
        tut = Decimal(r.randint(500, 50000))
        f = YevmiyeFisi(fis_no=f"YF{sb+i+1:06d}", tarih=date.today(), aciklama="Satış kaydı")
        f.satirlar = [YevmiyeSatir(hesap_kodu="120.01", aciklama="Alıcılar", borc=tut, alacak=0),
                      YevmiyeSatir(hesap_kodu="600.01", aciklama="Yurtiçi satışlar", borc=0, alacak=tut)]
        db.add(f)
    db.commit()

def add_unbalanced(db: Session):
    n = (db.scalar(select(func.max(YevmiyeFisi.id))) or 0) + 1
    f = YevmiyeFisi(fis_no=f"YF{n:06d}-X", tarih=date.today(), aciklama="DENGESİZ TEST FİŞİ")
    f.satirlar = [YevmiyeSatir(hesap_kodu="100.01", borc=Decimal("1000"), alacak=0), YevmiyeSatir(hesap_kodu="600.01", borc=0, alacak=Decimal("999.99"))]
    db.add(f); db.commit()

def seed(db: Session):
    ensure_admin(db)
    if not db.scalar(select(func.count(Cari.id))):
        add_demo(db, 6, 10, 6)
