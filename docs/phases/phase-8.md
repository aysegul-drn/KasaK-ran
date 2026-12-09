# Faz 8 — OTP-2 zinciri

**Takvim:** 2. Hafta – Çarşamba

## Hedef
OTP-2 zinciri.

## Dosyalar
`transfer.py (verify)`

## Adımlar
1. OTP-1 doğrulanınca OTP-2 üretilir ve gönderilir.
2. Durum makinesi: OTP1_PENDING → OTP2_PENDING → COMPLETED.
3. İki kod da onaylanmadan Excel yazımı başlamaz.

## Kabul kriteri
- OTP-1 olmadan OTP-2 gelmez; ikisi de tamamlanmadan aktarım başlamaz

## Test
`pytest -k faz8`

## Antigravity promptu
```
@transfer.py durum makinesini diyagramla.
```

## Kontrol listesi
- [ ] Kabul kriteri sağlandı
- [ ] Test geçti
- [ ] Güvenlik kuralları ihlal edilmedi
- [ ] Fazlar panosunda işaretlendi
