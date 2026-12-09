# Faz 0 — Başlangıç ve Çalışma Düzeni

## Hedef
Projeyi ayağa kaldır, kuralları yükle, çalışma ritmini belirle.

## Adımlar
1. Zip'i Antigravity'de aç; `AGENTS.md` ve `.agent/rules/` otomatik okunur.
2. Windows: `start.bat` • Mac/Linux: `bash start.sh` → http://localhost:8000 (admin / Admin!2026).
3. Her gün: yeni sohbet → `@AGENTS.md @ROADMAP.md` + günün 3 faz dosyası.

## Takvim
3 hafta, yalnızca Çarşamba ve Perşembe, günde 3 faz (Faz 1–18).

## Öncelik sırası
Güvenlik > Doğruluk (mizan/hash) > Performans > UI cilası.

## Token kuralı
Yalnızca aktif faz dosyası ve ilgili kod dosyaları açılır; yama uygula, tüm dosyayı yeniden yazma.

## Kontrol listesi
- [x] Ortam kuruldu (`.venv`, `backend/.env`, `frontend/dist`)
- [x] Uygulama doğrulandı (`/` 200, `/api/auth/login` 200, `/api/phases` 18 faz)
- [x] Kurallar ve çalışma ritmi doğrulandı (`.env` ve `.venv` git dışı)
