"""FAZ 3 doğrulama testleri: Minified JSON, deterministik GZIP (level 9, mtime=0), SHA-256, boyut kazancı ve zip-bomb koruması."""
import json
import pytest
from app.services import packer


def _sample_payload():
    return {
        "v": 1,
        "cariler": [
            {"id": i, "kod": f"C{i:03d}", "unvan": f"Örnek Muhasebe Ltd. Şti. #{i}", "vergi_no": f"12345678{i:02d}"}
            for i in range(1, 21)
        ],
        "faturalar": [
            {
                "id": i, "fatura_no": f"FAT-2026-{i:04d}", "cari_kod": f"C{i:03d}",
                "tarih": "2026-01-15", "ara_toplam": "1000.00", "kdv": "200.00", "toplam": "1200.00",
            }
            for i in range(1, 21)
        ],
        "fisler": [
            {
                "id": i, "fis_no": f"FIS-2026-{i:04d}", "tarih": "2026-01-15", "aciklama": "Satış kaydı",
                "satirlar": [
                    {"hesap_kodu": "120", "aciklama": "Alıcılar", "borc": "1200.00", "alacak": "0.00"},
                    {"hesap_kodu": "600", "aciklama": "Satışlar", "borc": "0.00", "alacak": "1200.00"},
                ],
            }
            for i in range(1, 21)
        ],
    }


def test_faz3_deterministic_hash_and_size_gain():
    p1 = _sample_payload()
    # Farkli anahtar siralamasi ile ayni veri -> ayni deterministik paket ve SHA-256
    p2 = {"fisler": p1["fisler"], "v": p1["v"], "faturalar": p1["faturalar"], "cariler": p1["cariler"]}

    gz1, h1 = packer.pack(p1)
    gz2, h2 = packer.pack(p2)
    assert gz1 == gz2
    assert h1 == h2 and len(h1) == 64

    raw_minified = json.dumps(p1, separators=(",", ":"), ensure_ascii=False, sort_keys=True).encode("utf-8")
    raw_pretty = json.dumps(p1, indent=2, ensure_ascii=False).encode("utf-8")
    assert len(raw_minified) < len(raw_pretty)
    assert len(gz1) < len(raw_minified)
    assert packer.unpack(gz1, h1) == p1


def test_faz3_tamper_and_zipbomb_protection(monkeypatch):
    payload = _sample_payload()
    gz, digest = packer.pack(payload)

    # 1 byte degistirilirse acilmadan HashMismatch firlatir
    corrupted = bytearray(gz)
    corrupted[-1] ^= 0xFF
    with pytest.raises(packer.HashMismatch):
        packer.unpack(bytes(corrupted), digest)

    # MAX_UNPACKED asilirsa ValueError firlatir (zip-bomb korumasi)
    monkeypatch.setattr(packer, "MAX_UNPACKED", 100)
    with pytest.raises(ValueError):
        packer.unpack(gz, digest)
