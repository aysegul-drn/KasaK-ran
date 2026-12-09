# Faz 6 — Mizan kontrolü + şema validasyonu

**Takvim:** 1. Hafta – Perşembe

## Hedef
Mizan kontrolü + şema validasyonu.

## Dosyalar
`backend/app/services/validator.py`

## Adımlar
1. Pydantic şemaları: tarih, tutar ≥ 0, hesap kodu deseni, fiş ≥ 2 satır, fatura ara+kdv=toplam.
2. `Decimal` ile fiş bazında Toplam Borç == Toplam Alacak.
3. Hata → `ValidationFailed`, aktarım REJECTED, bildirim + audit.

## Kabul kriteri
- Borç≠Alacak ise aktarım otomatik durur (422)

## Test
`pytest -k faz6`

## Antigravity promptu
```
@validator.py yeni bir şema kuralı ekle ve test yaz.
```

## Kontrol listesi
- [ ] Kabul kriteri sağlandı
- [ ] Test geçti
- [ ] Güvenlik kuralları ihlal edilmedi
- [ ] Fazlar panosunda işaretlendi
