import { useCallback, useEffect, useState } from "react";
import { api } from "../api";
import OtpModal from "./OtpModal";

const STEPS = ["Delta + Mizan + Paket", "SFTP yükleme", "OTP-1", "OTP-2", "Excel aktarımı"];
const stepIdx = (s) => ({ OTP1_PENDING: 2, OTP2_PENDING: 3, COMPLETED: 5 }[s] ?? -1);
const BADGE = { COMPLETED: "bg-emerald-100 text-emerald-700", FAILED: "bg-red-100 text-red-700", LOCKED: "bg-red-100 text-red-700", REJECTED: "bg-amber-100 text-amber-700", EXPIRED: "bg-slate-200 text-slate-600", OTP1_PENDING: "bg-blue-100 text-blue-700", OTP2_PENDING: "bg-blue-100 text-blue-700" };

function Stat({ label, value, icon }) {
  return <div className="card flex items-center gap-3"><div className="text-2xl">{icon}</div><div><div className="text-2xl font-bold tabular-nums">{value ?? "–"}</div><div className="text-xs text-slate-500">{label}</div></div></div>;
}

export default function Dashboard({ cfg, onUnauth }) {
  const [stats, setStats] = useState(null), [hist, setHist] = useState(null), [tr, setTr] = useState(null);
  const [busy, setBusy] = useState(false), [msg, setMsg] = useState(null), [modal, setModal] = useState(false);

  const load = useCallback(async () => {
    try { const [s, h] = await Promise.all([api.stats(), api.list()]); setStats(s); setHist(h); }
    catch (e) { if (e.status === 401) onUnauth(); }
  }, [onUnauth]);
  useEffect(() => { load(); }, [load]);

  const start = async () => {
    setBusy(true); setMsg(null);
    try {
      const t = await api.start();
      if (t.status === "NO_DATA") setMsg({ t: "info", m: "Aktarılacak yeni kayıt yok." });
      else { setTr(t); setModal(true); }
    } catch (e) { setMsg({ t: "err", m: e.message + (e.detail?.errors ? " — " + e.detail.errors[0] : "") }); }
    finally { setBusy(false); load(); }
  };
  const update = (t) => {
    setTr(t); load();
    if (t.status === "COMPLETED") { setModal(false); setMsg({ t: "ok", m: `${t.record_count} kayıt Excel'e aktarıldı.` }); }
  };
  const dev = async (a) => { try { await api.dev(a, tr?.id); setMsg({ t: "info", m: `Simülasyon: ${a}` }); load(); } catch (e) { setMsg({ t: "err", m: e.message }); } };
  const idx = tr ? stepIdx(tr.status) : -1;

  return (
    <div className="space-y-4">
      <div className="grid grid-cols-2 gap-3 md:grid-cols-4">
        <Stat icon="👥" label="Bekleyen cari" value={stats?.pending.cari} />
        <Stat icon="🧾" label="Bekleyen fatura" value={stats?.pending.fatura} />
        <Stat icon="📒" label="Bekleyen fiş" value={stats?.pending.fis} />
        <Stat icon="🕒" label="Son aktarım" value={stats?.last_sync ? new Date(stats.last_sync + "Z").toLocaleTimeString("tr-TR", { hour: "2-digit", minute: "2-digit" }) : "—"} />
      </div>

      <div className="card space-y-4">
        <div className="flex flex-wrap items-center justify-between gap-3">
          <div><h2 className="font-bold">Verileri İçe Aktar</h2><p className="text-sm text-slate-500">Yalnızca yeni/değişen kayıtlar • gzip + SHA-256 • dosya {cfg?.file_ttl_min ?? 10} dk sonra imha</p></div>
          <button className="btn-primary" onClick={start} disabled={busy || !stats?.total}>{busy ? "Hazırlanıyor…" : `İçe aktar (${stats?.total ?? 0})`}</button>
        </div>
        <ol className="grid grid-cols-5 gap-1 text-center text-[10px] sm:text-xs">
          {STEPS.map((s, i) => <li key={s} className={`rounded-lg p-2 ${i < idx ? "bg-emerald-100 text-emerald-700 dark:bg-emerald-950" : i === idx ? "animate-pulse bg-brand-50 font-semibold text-brand-700 dark:bg-brand-900 dark:text-white" : "bg-slate-100 text-slate-400 dark:bg-slate-800"}`}>{i < idx ? "✓ " : ""}{s}</li>)}
        </ol>
        {msg && <p role="status" className={`rounded-lg p-3 text-sm ${msg.t === "ok" ? "bg-emerald-50 text-emerald-700" : msg.t === "err" ? "bg-red-50 text-red-700" : "bg-slate-100 text-slate-600 dark:bg-slate-800 dark:text-slate-300"}`}>{msg.m}</p>}
        {tr?.status === "COMPLETED" && <button className="btn-ghost" onClick={() => api.excel(tr.id)}>⬇ Excel'i indir (.xlsx)</button>}
        {tr && !["COMPLETED"].includes(tr.status) && !modal && <button className="btn-ghost" onClick={() => setModal(true)}>Doğrulamaya devam et</button>}
      </div>

      <div className="card">
        <h2 className="mb-2 font-bold">Son aktarımlar</h2>
        {!hist ? <div className="h-16 animate-pulse rounded-lg bg-slate-100 dark:bg-slate-800" /> : !hist.length ? <p className="py-4 text-center text-sm text-slate-400">Henüz aktarım yok</p> :
          <ul className="divide-y divide-slate-100 dark:divide-slate-800">{hist.map((h) => (
            <li key={h.id} className="flex items-center justify-between gap-2 py-2 text-sm">
              <div className="min-w-0"><div className="truncate font-mono text-xs text-slate-500">{h.id.slice(0, 8)} • {h.record_count} kayıt</div>{h.error && <div className="truncate text-xs text-red-600">{h.error}</div>}</div>
              <div className="flex items-center gap-2">{h.excel_ready && <button className="text-xs text-brand-600 underline" onClick={() => api.excel(h.id)}>Excel</button>}<span className={`rounded-full px-2 py-0.5 text-xs font-semibold ${BADGE[h.status] || ""}`}>{h.status}</span></div>
            </li>))}</ul>}
      </div>

      {cfg?.env === "dev" && (
        <details className="card text-sm"><summary className="cursor-pointer font-semibold">🧪 Güvenlik simülasyonları (dev)</summary>
          <div className="mt-3 flex flex-wrap gap-2">
            <button className="btn-ghost" onClick={() => dev("new-data")}>+ Yeni kayıt ekle</button>
            <button className="btn-ghost" onClick={() => dev("unbalanced")}>Dengesiz fiş ekle</button>
            <button className="btn-ghost" onClick={() => dev("fail-excel")}>Excel hatası simüle et</button>
            <button className="btn-ghost" disabled={!tr} onClick={() => dev("tamper")}>Dosyayı boz (hash)</button>
          </div></details>)}

      {modal && tr && <OtpModal transfer={tr} onUpdate={update} onClose={() => setModal(false)} />}
    </div>
  );
}
