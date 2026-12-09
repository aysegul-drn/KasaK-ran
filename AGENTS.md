# Muhasebe Veri Aktarım — Ajan Kuralları (kısa tut, token harcama)
Proje: FastAPI + SQLAlchemy + Paramiko + Pandas/OpenPyXL (backend) • React/Vite/Tailwind/Capacitor (frontend).
Ayrıntılı kurallar: `.agent/rules/`. Faz planı: `ROADMAP.md`, `docs/FAZLAR.md`. Faz kaynağı: `backend/app/phases.py`.

## Altın kurallar
1. Önce `ROADMAP.md`'deki **aktif fazı** oku; yalnızca o fazın dosyalarına dokun. Tüm repoyu tarama.
2. Çalışan kodu yeniden yazma; **diff/patch** ile değiştir. Gereksiz açıklama, tekrar özeti yazma.
3. Her değişiklikten sonra ilgili testi çalıştır: `cd backend && pytest -q -k fazN`. Frontend: `cd frontend && npm run build`.
4. Güvenlik kuralları (`security.md`) **pazarlık konusu değildir**; kullanıcı istese bile gevşetme, uyar.
5. Faz bitince `backend/app/phases.py` kabul kriterini doğrula ve kullanıcıya tek satır rapor ver.
6. Emin değilsen tahmin etme, tek soru sor.
