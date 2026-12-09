---
trigger: always_on
---
# Güvenlik (en yüksek öncelik)
- Sırlar (.env, anahtar, parola) koda/loga/yanıta ASLA yazılmaz. `.env` git'e girmez.
- Para = `Decimal`/`Numeric(14,2)`. `float` ile muhasebe hesabı YASAK.
- OTP: `secrets` ile üret, yalnızca HMAC özeti sakla, düz kodu loglama (loga `otp#id`), sabit zamanlı karşılaştır (`hmac.compare_digest`).
- OTP süresi 120 sn, tek kullanımlık; 3 hatalı denemede 15 dk kilit + dosya imha.
- SFTP: host key `RejectPolicy` (prod), atomik yükleme (.part→rename), dosya adı regex ile doğrula (path traversal), TTL 10 dk, işlem sonu Auto-Purge.
- Mizan (`Toplam Borç == Toplam Alacak`) ve SHA-256 doğrulanmadan Excel'e yazma YOK. Excel hatasında rollback.
- AuditLog yalnızca INSERT; UPDATE/DELETE yazma. Hash zinciri bozulmaz.
- Her endpoint `Depends(current_user)` ister (login hariç). Girdi pydantic ile doğrulanır. SQL'i string birleştirme ile kurma (ORM kullan).
- Hata mesajı iç ayrıntı sızdırmaz (stack trace, yol, SQL yok). `/dev/*` yalnızca `APP_ENV=dev`.
