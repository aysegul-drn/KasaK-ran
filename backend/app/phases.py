"""18 fazın tek kaynağı. Hem To-Do panosu (API) hem docs/FAZLAR.md buradan üretilir."""
P = lambda n, h, g, b, d, k, t, pr: dict(n=n, hafta=h, gun=g, baslik=b, dosyalar=d, kabul=k, test=t, prompt=pr)
PHASES = [
 P(1,1,"Çarşamba","Mimari, .env, SQL tabloları","backend/app/config.py, database.py, models.py, .env.example","Tablolar oluşur, .env okunur, SECRET_KEY rastgele","pytest -k faz1","@backend Faz 1'i doğrula: tablolar+.env. Sadece eksik varsa düzelt."),
 P(2,1,"Çarşamba","Delta Sync sorguları","backend/app/services/delta_sync.py","Sadece yeni/değişen kayıtlar gelir; aktarılan tekrar gelmez","pytest -k faz2","@delta_sync.py güncellenen kaydın tekrar delta'ya girdiğini test et."),
 P(3,1,"Çarşamba","Minified JSON + GZIP + SHA-256","backend/app/services/packer.py","Aynı veri = aynı hash; gzip < ham JSON","pytest -k faz3","@packer.py deterministik hash ve boyut kazancını ölç."),
 P(4,1,"Perşembe","Paramiko SFTP yükleme","backend/app/services/sftp.py","Atomik yükleme (.part→rename), host key reddi varsayılan","pytest -k faz4","@sftp.py gerçek sunucu modunu (SFTP_MODE=sftp) .env ile dene."),
 P(5,1,"Perşembe","10 dk TTL + Auto-Purge","sftp.py (purge_expired), main.py (arka plan döngüsü), transfer.py","TTL dolan dosya silinir, aktarım sonrası dosya kalmaz","pytest -k faz5","@sftp.py TTL'i 1 dk yapıp purge döngüsünü doğrula."),
 P(6,1,"Perşembe","Mizan kontrolü + şema validasyonu","backend/app/services/validator.py","Borç≠Alacak ise aktarım otomatik durur (422)","pytest -k faz6","@validator.py yeni bir şema kuralı ekle ve test yaz."),
 P(7,2,"Çarşamba","OTP-1 üretim + 120 sn + doğrulama","backend/app/services/otp.py, transfer.py","6 hane, HMAC özet saklanır, 120 sn sonra geçersiz","pytest -k faz7","@otp.py süre aşımı testini zaman atlatarak yaz."),
 P(8,2,"Çarşamba","OTP-2 zinciri","transfer.py (verify)","OTP-1 olmadan OTP-2 gelmez; ikisi de tamamlanmadan aktarım başlamaz","pytest -k faz8","@transfer.py durum makinesini diyagramla."),
 P(9,2,"Çarşamba","Brute-force kilidi + bildirim","transfer.py, services/notifier.py","3 hatalı → 15 dk kilit + dosya imha + bildirim","pytest -k faz9","@notifier.py Telegram bot ayarlarını .env'e ekleyip dene."),
 P(10,2,"Perşembe","SFTP indirme + hash doğrulama","transfer.py (_execute), packer.unpack","Bozuk paket → HASH_MISMATCH, aktarım iptal","pytest -k faz10","@packer.py bozuk byte ile test et."),
 P(11,2,"Perşembe","GZIP aç → kurumsal Excel","backend/app/services/excel_engine.py","4 sayfa, başlık stili, para/tarih formatı, filtre","pytest -k faz11","@excel_engine.py firma logosu/renk ekle."),
 P(12,2,"Perşembe","Rollback + değiştirilemez Audit Log","transfer.py (_fail), services/audit.py, models.py","Excel hatasında SQL geri alınır; audit UPDATE/DELETE engelli, zincir doğrulanır","pytest -k faz12","@audit.py zincir doğrulamasına rapor endpoint'i ekle."),
 P(13,3,"Çarşamba","React+Tailwind panel + canlı akış","frontend/src/App.jsx, components/Dashboard.jsx","Sade panel, canlı işlem adımları, bekleyen kayıt kartları","npm run build","@Dashboard.jsx boş durum ve yükleniyor iskeleti ekle."),
 P(14,3,"Çarşamba","OTP modalları + sayaç + telefon önizleme","components/OtpModal.jsx, PhoneFeed.jsx","Geri sayım, kalan deneme, canlı bildirim","manuel: akışı çalıştır","@OtpModal.jsx 6 kutulu OTP girişi + yapıştırma desteği."),
 P(15,3,"Çarşamba","18 faz To-Do panosu + Audit ekranı","components/PhaseBoard.jsx, AuditLog.jsx","Fazlar işaretlenir (kalıcı), audit zincir durumu görünür","manuel","@PhaseBoard.jsx haftaya göre filtre ekle."),
 P(16,3,"Perşembe","Responsive + Capacitor Android projesi","frontend/capacitor.config.json, build-apk.sh/bat","Mobil düzen bozulmaz, android/ klasörü oluşur","bash build-apk.sh <PC_IP>","@capacitor.config.json cleartext/https ayarını yayın için sertleştir."),
 P(17,3,"Perşembe","APK derle + uçtan uca mobil test","android/app/build/outputs/apk/debug/","Telefonda login→OTP-1→OTP-2→Excel akışı çalışır","manuel (cihaz)","APK'da bildirim akışını Telegram ile test et."),
 P(18,3,"Perşembe","Sızma simülasyonları + README + demo","backend/tests/test_security.py, README.md","Hatalı OTP, bozuk hash, dengesiz fiş, rollback testleri geçer","pytest -q","@test_security.py yeni saldırı senaryosu ekle."),
]
