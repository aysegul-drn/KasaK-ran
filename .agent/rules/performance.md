---
trigger: always_on
---
# Hız / Performans
- Delta Sync: yalnızca `is_transferred=0` veya `updated_at > son_aktarım`. Tam tablo çekme yok.
- Paket: minified JSON + deterministik GZIP (level 9). Büyük listeyi bellekte çoğaltma; gerekirse parça parça işle.
- DB: sorgularda indeks kullan (`ix_*_delta`), N+1 yok (`selectin`/join), toplu `UPDATE ... IN (...)`.
- Ağır iş (SFTP, Excel) UI isteğini bloke etmeden kısa tut; arka plan döngüsü `asyncio.to_thread`.
- Frontend: gereksiz bağımlılık ekleme (şu an yalnız React). Polling 2 sn, büyük listede sınır. Kod bölme gerekirse `React.lazy`.
- GZip middleware açık; `/api` yanıtları `no-store`, statik dosyalar cache'li.
