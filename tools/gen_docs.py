"""docs/FAZLAR.md ve ROADMAP.md'yi backend/app/phases.py'den üretir:  python tools/gen_docs.py"""
import runpy, pathlib
root = pathlib.Path(__file__).resolve().parent.parent
PH = runpy.run_path(str(root / "backend/app/phases.py"))["PHASES"]
out = ["# Fazlar (token dostu çalışma kartları)\n", "Her fazda: **dosyalar → kabul → test → Antigravity promptu**. Prompt'u yeni sohbete `@ROADMAP.md` ile birlikte yapıştır.\n"]
road = ["# YOL HARİTASI — 3 hafta, Çarşamba + Perşembe, 18 faz\n",
        "> Durum: kod iskeleti **tamamlandı ve çalışır**. Haftalık çalışma = ilgili fazı doğrula/geliştir, testi geç, `Fazlar` sekmesinden işaretle.\n",
        "| Hafta/Gün | Faz | Konu | Test |", "|---|---|---|---|"]
cur = None
for p in PH:
    g = f"{p['hafta']}. Hafta – {p['gun']}"
    if g != cur: out.append(f"\n## {g}\n"); cur = g
    out += [f"### Faz {p['n']}: {p['baslik']}", f"- **Dosyalar:** `{p['dosyalar']}`", f"- **Kabul:** {p['kabul']}", f"- **Test:** `{p['test']}`", f"- **Prompt:** `{p['prompt']}`\n"]
    road.append(f"| {g} | {p['n']} | {p['baslik']} | `{p['test']}` |")
road += ["", "## Her gün için 4 adımlık rutin (token tasarrufu)",
         "1. Yeni sohbet → `@AGENTS.md @ROADMAP.md` + günün 3 fazının promptları (`docs/FAZLAR.md`).",
         "2. Ajan yalnızca o fazların dosyalarını açar, yama uygular.", "3. Test: `cd backend && pytest -q` (+ `npm run build`).",
         "4. `Fazlar` sekmesinde işaretle, commit at, sohbeti kapat.", "",
         "## Öncelik sırası (çatışmada)", "Güvenlik > Doğruluk (mizan/hash) > Performans > UI cilası."]
(root / "docs/FAZLAR.md").write_text("\n".join(out), encoding="utf-8")
(root / "ROADMAP.md").write_text("\n".join(road), encoding="utf-8")
print("docs üretildi")
