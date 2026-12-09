"""FAZ 2 doğrulama testleri: Delta Sync, updated_at koruması, güncellenen kaydın tekrar delta'ya girmesi, N+1 engeli."""
from datetime import date, datetime, timedelta
from decimal import Decimal
from sqlalchemy import create_engine, event
from sqlalchemy.orm import sessionmaker
from app.database import Base
from app.models import Cari, Fatura, Transfer, YevmiyeFisi, YevmiyeSatir
from app.services import delta_sync


def _mem_session():
    eng = create_engine("sqlite:///:memory:")
    Base.metadata.create_all(eng)
    return eng, sessionmaker(bind=eng, autoflush=False, expire_on_commit=False)()


def test_faz2_delta_mark_and_reenter_on_update():
    _, db = _mem_session()
    t0 = datetime(2026, 1, 1, 10, 0, 0)

    c1 = Cari(kod="C001", unvan="Alfa A.S.", vergi_no="1111111111", updated_at=t0)
    c2 = Cari(kod="C002", unvan="Beta Ltd.", vergi_no="2222222222", updated_at=t0)
    db.add_all([c1, c2])
    db.flush()

    f1 = Fatura(
        fatura_no="FAT-001", cari_id=c1.id, tarih=date(2026, 1, 1),
        ara_toplam=Decimal("100.00"), kdv=Decimal("20.00"), toplam=Decimal("120.00"), updated_at=t0,
    )
    fis1 = YevmiyeFisi(
        fis_no="FIS-001", tarih=date(2026, 1, 1), aciklama="Acilis", updated_at=t0,
        satirlar=[
            YevmiyeSatir(hesap_kodu="100", borc=Decimal("120.00"), alacak=Decimal("0.00")),
            YevmiyeSatir(hesap_kodu="600", borc=Decimal("0.00"), alacak=Decimal("120.00")),
        ],
    )
    db.add_all([f1, fis1])
    db.commit()

    # 1) Ilk delta tum aktarilmamis kayitlari getirir; para alanlari str (float degil)
    d1 = delta_sync.get_delta(db)
    assert delta_sync.count(d1) == 4
    assert isinstance(d1["faturalar"][0]["toplam"], str)
    assert d1["faturalar"][0]["toplam"] == "120.00"

    # 2) mark_transferred() updated_at'i degistirmeden isaretler; COMPLETED sonrasi delta bosalir
    delta_sync.mark_transferred(db, d1)
    sync_time = t0 + timedelta(seconds=5)
    db.add(Transfer(id="tr-1", user="admin", status="COMPLETED", completed_at=sync_time))
    db.commit()

    db.refresh(c1)
    assert c1.is_transferred == 1
    assert c1.updated_at == t0
    assert delta_sync.count(delta_sync.get_delta(db)) == 0

    # 3) Aktarilmis kayit guncellenince (updated_at > last_sync) tekrar delta'ya girer
    c1.unvan = "Alfa Holding A.S."
    c1.updated_at = sync_time + timedelta(seconds=10)
    db.commit()

    d2 = delta_sync.get_delta(db)
    assert [c["kod"] for c in d2["cariler"]] == ["C001"]
    assert d2["faturalar"] == []
    assert d2["fisler"] == []
    assert delta_sync.count(d2) == 1

    # 4) Yeni kayit eklendiginde yalnizca yeni/degisenler gelir
    f2 = Fatura(
        fatura_no="FAT-002", cari_id=c2.id, tarih=date(2026, 1, 2),
        ara_toplam=Decimal("50.00"), kdv=Decimal("10.00"), toplam=Decimal("60.00"),
        updated_at=sync_time + timedelta(seconds=15),
    )
    db.add(f2)
    db.commit()

    d3 = delta_sync.get_delta(db)
    assert [c["kod"] for c in d3["cariler"]] == ["C001"]
    assert [f["fatura_no"] for f in d3["faturalar"]] == ["FAT-002"]
    assert d3["fisler"] == []


def test_faz2_no_n_plus_one_on_fatura_cari():
    eng, db = _mem_session()
    cariler = [Cari(kod=f"C{i:03d}", unvan=f"Firma {i}", vergi_no=f"10000000{i:02d}") for i in range(10)]
    db.add_all(cariler)
    db.flush()
    for i, c in enumerate(cariler):
        db.add(Fatura(
            fatura_no=f"FAT-{i:03d}", cari_id=c.id, tarih=date(2026, 1, 1),
            ara_toplam=Decimal("10.00"), kdv=Decimal("2.00"), toplam=Decimal("12.00"),
        ))
    db.commit()
    db.expire_all()

    queries = []
    event.listen(eng, "before_cursor_execute", lambda *a: queries.append(a[2]))
    d = delta_sync.get_delta(db)
    assert len(d["faturalar"]) == 10
    # last_sync + cari + fatura + selectin(cari) + fis = en fazla 6 sorgu (10+ N+1 yok)
    assert len(queries) <= 6
