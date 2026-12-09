---
trigger: glob
globs: frontend/**
---
# UI / UX (modern şablon)
- Mobil-öncelikli (Tailwind), alt sekme çubuğu mobilde, üst menü masaüstünde. Dokunma hedefi ≥ 44px.
- Açık/koyu tema `prefers-color-scheme` ile otomatik (`dark:` sınıfları).
- Her asenkron işlemde: yükleniyor iskeleti, boş durum, hata mesajı (`role="alert"`), başarı geri bildirimi.
- OTP: `inputMode="numeric"`, `autoComplete="one-time-code"`, geri sayım çubuğu, kalan hak göstergesi, son 20 sn kırmızı.
- Renk tek başına anlam taşımaz (ikon/metin ekle). Odak halkası görünür. Türkçe metin, kısa ve net.
- Yeni bileşen `components/` altında, tek sorumluluk, ~150 satırı geçmesin. Yeni UI kütüphanesi ekleme.
