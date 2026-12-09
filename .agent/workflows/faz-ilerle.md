---
description: Aktif fazı doğrula, test et ve sonraki faza geç
---
1. `backend/app/phases.py` içinden kullanıcının söylediği faz numarasını oku (yalnızca o kayıt).
2. "dosyalar" alanındaki dosyaları aç; "kabul" kriterine göre eksik/hata var mı bak.
3. Eksik varsa minimum yama ile düzelt. Güvenlik kuralları (`.agent/rules/security.md`) ihlal edilmesin.
4. "test" alanındaki komutu çalıştır (`cd backend && pytest -q -k fazN` veya `cd frontend && npm run build`).
5. Sonucu 3 satırda raporla: ✅/❌ kabul, değişen dosyalar, sonraki faz önerisi. `PhaseBoard`'dan işaretlemeyi hatırlat.
