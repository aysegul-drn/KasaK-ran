# YOL HARİTASI — 3 hafta, Çarşamba + Perşembe, 18 faz

> Durum: kod iskeleti **tamamlandı ve çalışır**. Haftalık çalışma = ilgili fazı doğrula/geliştir, testi geç, `Fazlar` sekmesinden işaretle.

| Hafta/Gün | Faz | Konu | Test |
|---|---|---|---|
| 1. Hafta – Çarşamba | 1 | Mimari, .env, SQL tabloları | `pytest -k faz1` |
| 1. Hafta – Çarşamba | 2 | Delta Sync sorguları | `pytest -k faz2` |
| 1. Hafta – Çarşamba | 3 | Minified JSON + GZIP + SHA-256 | `pytest -k faz3` |
| 1. Hafta – Perşembe | 4 | Paramiko SFTP yükleme | `pytest -k faz4` |
| 1. Hafta – Perşembe | 5 | 10 dk TTL + Auto-Purge | `pytest -k faz5` |
| 1. Hafta – Perşembe | 6 | Mizan kontrolü + şema validasyonu | `pytest -k faz6` |
| 2. Hafta – Çarşamba | 7 | OTP-1 üretim + 120 sn + doğrulama | `pytest -k faz7` |
| 2. Hafta – Çarşamba | 8 | OTP-2 zinciri | `pytest -k faz8` |
| 2. Hafta – Çarşamba | 9 | Brute-force kilidi + bildirim | `pytest -k faz9` |
| 2. Hafta – Perşembe | 10 | SFTP indirme + hash doğrulama | `pytest -k faz10` |
| 2. Hafta – Perşembe | 11 | GZIP aç → kurumsal Excel | `pytest -k faz11` |
| 2. Hafta – Perşembe | 12 | Rollback + değiştirilemez Audit Log | `pytest -k faz12` |
| 3. Hafta – Çarşamba | 13 | React+Tailwind panel + canlı akış | `npm run build` |
| 3. Hafta – Çarşamba | 14 | OTP modalları + sayaç + telefon önizleme | `manuel: akışı çalıştır` |
| 3. Hafta – Çarşamba | 15 | 18 faz To-Do panosu + Audit ekranı | `manuel` |
| 3. Hafta – Perşembe | 16 | Responsive + Capacitor Android projesi | `bash build-apk.sh <PC_IP>` |
| 3. Hafta – Perşembe | 17 | APK derle + uçtan uca mobil test | `manuel (cihaz)` |
| 3. Hafta – Perşembe | 18 | Sızma simülasyonları + README + demo | `pytest -q` |

## Her gün için 4 adımlık rutin (token tasarrufu)
1. Yeni sohbet → `@AGENTS.md @ROADMAP.md` + günün 3 fazının promptları (`docs/FAZLAR.md`).
2. Ajan yalnızca o fazların dosyalarını açar, yama uygular.
3. Test: `cd backend && pytest -q` (+ `npm run build`).
4. `Fazlar` sekmesinde işaretle, commit at, sohbeti kapat.

## Öncelik sırası (çatışmada)
Güvenlik > Doğruluk (mizan/hash) > Performans > UI cilası.