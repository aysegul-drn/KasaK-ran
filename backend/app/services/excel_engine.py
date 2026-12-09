"""FAZ 11 - Kurumsal biçimli .xlsx üretimi (Pandas + OpenPyXL). Atomik: önce .tmp, başarılıysa yeniden adlandır."""
import os
from decimal import Decimal
from pathlib import Path
import pandas as pd
from openpyxl.styles import Alignment, Font, PatternFill

SIM = {"fail_once": False}   # Faz 12/18 testi: yazma hatası simülasyonu
NAVY = PatternFill("solid", fgColor="1F3A5F")
MONEY = {"ara_toplam", "kdv", "toplam", "borc", "alacak"}

def _f(v): return float(Decimal(v))

def write(payload: dict, meta: dict, dest_dir: Path, name: str) -> Path:
    dest_dir.mkdir(parents=True, exist_ok=True)
    tmp, final = dest_dir / f".{name}.tmp", dest_dir / name
    cariler = pd.DataFrame(payload["cariler"], columns=["kod", "unvan", "vergi_no"])
    fat = pd.DataFrame(payload["faturalar"], columns=["fatura_no", "cari_kod", "tarih", "ara_toplam", "kdv", "toplam"])
    rows = [{"fis_no": f["fis_no"], "tarih": f["tarih"], "hesap_kodu": s["hesap_kodu"], "aciklama": s["aciklama"] or f["aciklama"],
             "borc": s["borc"], "alacak": s["alacak"]} for f in payload["fisler"] for s in f["satirlar"]]
    yev = pd.DataFrame(rows, columns=["fis_no", "tarih", "hesap_kodu", "aciklama", "borc", "alacak"])
    for df in (fat, yev):
        df["tarih"] = pd.to_datetime(df["tarih"]).dt.date
        for c in MONEY & set(df.columns): df[c] = df[c].map(_f)
    ozet = pd.DataFrame({"Alan": ["Aktarım No", "Kayıt Sayısı", "SHA-256", "Oluşturulma (UTC)"],
                         "Değer": [meta["id"], meta["count"], meta["sha256"], meta["at"]]})
    try:
        with pd.ExcelWriter(tmp, engine="openpyxl", datetime_format="DD.MM.YYYY") as xw:
            for ad, df in (("Özet", ozet), ("Cariler", cariler), ("Faturalar", fat), ("Yevmiye", yev)):
                df.to_excel(xw, sheet_name=ad, index=False)
                ws = xw.sheets[ad]
                for c in ws[1]:
                    c.fill, c.font, c.alignment = NAVY, Font(bold=True, color="FFFFFF"), Alignment(horizontal="center")
                ws.freeze_panes = "A2"; ws.auto_filter.ref = ws.dimensions
                for i, col in enumerate(df.columns, 1):
                    w = max([len(str(col))] + [len(str(x)) for x in df[col].head(200)]) + 3
                    ws.column_dimensions[ws.cell(1, i).column_letter].width = min(w, 60)
                    if col in MONEY:
                        for cell in ws.iter_rows(min_row=2, min_col=i, max_col=i):
                            cell[0].number_format = "#,##0.00"
                    if col == "tarih":
                        for cell in ws.iter_rows(min_row=2, min_col=i, max_col=i):
                            cell[0].number_format = "DD.MM.YYYY"
        if SIM["fail_once"]:
            SIM["fail_once"] = False
            raise RuntimeError("Simüle edilmiş Excel yazma hatası")
        os.replace(tmp, final)
        return final
    except Exception:
        tmp.unlink(missing_ok=True)
        raise
