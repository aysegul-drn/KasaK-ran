# Faz 1 — Mimari, .env, SQL tabloları

**Takvim:** 1. Hafta – Çarşamba

## Hedef
Mimari, .env, SQL tabloları.

## Dosyalar
`backend/app/config.py, database.py, models.py, .env.example`

## Adımlar
1. Klasör yapısını ve `.env.example` dosyasını doğrula; `python backend/setup_env.py` ile `.env` üret.
2. `models.py` içinde Cari, Fatura, YevmiyeFisi, YevmiyeSatir tablolarını kontrol et (Numeric(14,2), delta indeksleri).
3. Sistem tabloları: users, transfers, otp_codes, audit_log, notifications, phase_progress.

## Kabul kriteri
- Tablolar oluşur, .env okunur, SECRET_KEY rastgele

## Test
`pytest -k faz1`

## Antigravity promptu
```
@backend Faz 1'i doğrula: tablolar+.env. Sadece eksik varsa düzelt.
```

## Kontrol listesi
- [x] Kabul kriteri sağlandı
- [x] Test geçti
- [x] Güvenlik kuralları ihlal edilmedi
- [ ] Fazlar panosunda işaretlendi
