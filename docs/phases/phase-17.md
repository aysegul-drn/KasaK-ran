# Faz 17 — APK derle + uçtan uca mobil test

**Takvim:** 3. Hafta – Perşembe

## Hedef
APK derle + uçtan uca mobil test.

## Dosyalar
`android/app/build/outputs/apk/debug/`

## Adımlar
1. APK'yı derle ve telefona kur; PC IP'sini `VITE_API_URL` ile ver.
2. Akış: login → OTP-1 → OTP-2 → Excel.
3. Telegram ile gerçek bildirimi dene.

## Kabul kriteri
- Telefonda login→OTP-1→OTP-2→Excel akışı çalışır

## Test
`manuel (cihaz)`

## Antigravity promptu
```
APK'da bildirim akışını Telegram ile test et.
```

## Kontrol listesi
- [ ] Kabul kriteri sağlandı
- [ ] Test geçti
- [ ] Güvenlik kuralları ihlal edilmedi
- [ ] Fazlar panosunda işaretlendi
