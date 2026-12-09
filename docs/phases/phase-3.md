# Faz 3 — Minified JSON + GZIP + SHA-256

**Takvim:** 1. Hafta – Çarşamba

## Hedef
Minified JSON + GZIP + SHA-256.

## Dosyalar
`backend/app/services/packer.py`

## Adımlar
1. `pack()`: minified JSON → deterministik GZIP (mtime=0) → SHA-256.
2. `unpack()`: önce hash doğrula, sonra aç; 50 MB sınırı (zip-bomb koruması).
3. Ham JSON ile gzip boyutunu karşılaştır.

## Kabul kriteri
- Aynı veri = aynı hash; gzip < ham JSON

## Test
`pytest -k faz3`

## Antigravity promptu
```
@packer.py deterministik hash ve boyut kazancını ölç.
```

## Kontrol listesi
- [ ] Kabul kriteri sağlandı
- [ ] Test geçti
- [ ] Güvenlik kuralları ihlal edilmedi
- [ ] Fazlar panosunda işaretlendi
