# Faz 2 — Delta Sync sorguları

**Takvim:** 1. Hafta – Çarşamba

## Hedef
Delta Sync sorguları.

## Dosyalar
`backend/app/services/delta_sync.py`

## Adımlar
1. `get_delta()` yalnızca `is_transferred=0` veya `updated_at > son_aktarım` kayıtlarını döndürsün.
2. `mark_transferred()` updated_at'e dokunmadan işaretlesin.
3. Aktarılan kaydın tekrar gelmediğini, güncellenince geri geldiğini test et.

## Kabul kriteri
- Sadece yeni/değişen kayıtlar gelir; aktarılan tekrar gelmez

## Test
`pytest -k faz2`

## Antigravity promptu
```
@delta_sync.py güncellenen kaydın tekrar delta'ya girdiğini test et.
```

## Kontrol listesi
- [x] Kabul kriteri sağlandı
- [x] Test geçti
- [x] Güvenlik kuralları ihlal edilmedi
- [ ] Fazlar panosunda işaretlendi
