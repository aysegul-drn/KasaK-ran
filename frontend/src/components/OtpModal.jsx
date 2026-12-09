import { useEffect, useRef, useState } from "react";
import { api } from "../api";

export default function OtpModal({ transfer, onUpdate, onClose }) {
  const [code, setCode] = useState(""), [err, setErr] = useState(""), [busy, setBusy] = useState(false);
  const [left, setLeft] = useState(transfer.otp_seconds_left);
  const [tries, setTries] = useState(transfer.remaining_attempts);
  const ref = useRef(null);
  const stage = transfer.stage, dead = ["LOCKED", "EXPIRED", "FAILED", "COMPLETED"].includes(transfer.status);

  useEffect(() => { setLeft(transfer.otp_seconds_left); setCode(""); setErr(""); ref.current?.focus(); }, [transfer.stage, transfer.otp_seconds_left]);
  useEffect(() => { if (dead) return; const t = setInterval(() => setLeft((s) => Math.max(0, s - 1)), 1000); return () => clearInterval(t); }, [dead]);

  const submit = async (e) => {
    e?.preventDefault(); if (code.length !== 6 || busy) return;
    setBusy(true); setErr("");
    try { onUpdate(await api.verify(transfer.id, code)); }
    catch (x) {
      const d = x.detail || {};
      if (d.remaining_attempts !== undefined) setTries(d.remaining_attempts);
      setErr(x.message + (d.remaining_attempts !== undefined ? ` Kalan hak: ${d.remaining_attempts}` : ""));
      if ([409, 410, 423, 500].includes(x.status)) onUpdate({ ...transfer, status: d.code === "LOCKED" ? "LOCKED" : d.code === "OTP_EXPIRED" ? "EXPIRED" : "FAILED", error: x.message });
      setCode("");
    } finally { setBusy(false); }
  };
  const pct = Math.round((left / 120) * 100), low = left <= 20;

  return (
    <div className="fixed inset-0 z-30 grid place-items-end bg-black/50 p-0 sm:place-items-center sm:p-4" role="dialog" aria-modal="true">
      <form onSubmit={submit} className="card w-full max-w-sm animate-pop space-y-4 rounded-b-none p-5 sm:rounded-b-2xl">
        <div className="flex items-center justify-between"><h2 className="text-lg font-bold">Güvenlik doğrulaması {stage}/2</h2><button type="button" onClick={onClose} className="text-slate-400" aria-label="Kapat">✕</button></div>
        <div className="flex gap-2">{[1, 2].map((s) => <div key={s} className={`h-1.5 flex-1 rounded-full ${s <= stage ? "bg-brand-600" : "bg-slate-200 dark:bg-slate-700"}`} />)}</div>
        {!dead ? (<>
          <p className="text-sm text-slate-500">Telefonunuza gelen <b>{stage}. kodu</b> girin.</p>
          <input ref={ref} className="input text-center text-3xl font-bold tracking-[.4em]" inputMode="numeric" autoComplete="one-time-code" maxLength={6}
                 value={code} onChange={(e) => setCode(e.target.value.replace(/\D/g, "").slice(0, 6))} placeholder="••••••" />
          <div><div className="mb-1 flex justify-between text-xs"><span className={low ? "font-bold text-red-600" : "text-slate-500"}>⏱ {String(Math.floor(left / 60)).padStart(2, "0")}:{String(left % 60).padStart(2, "0")}</span><span className="text-slate-500">Kalan hak: {tries}</span></div>
            <div className="h-1.5 rounded-full bg-slate-200 dark:bg-slate-700"><div className={`h-full rounded-full transition-all ${low ? "bg-red-500" : "bg-brand-500"}`} style={{ width: pct + "%" }} /></div></div>
          {err && <p role="alert" className="rounded-lg bg-red-50 p-2 text-sm text-red-700 dark:bg-red-950 dark:text-red-300">{err}</p>}
          <button className="btn-primary w-full" disabled={code.length !== 6 || busy || left === 0}>{busy ? "Doğrulanıyor…" : "Doğrula"}</button>
        </>) : (<>
          <p role="alert" className="rounded-lg bg-red-50 p-3 text-sm text-red-700 dark:bg-red-950 dark:text-red-300">{transfer.error || "İşlem sonlandı."}</p>
          <button type="button" className="btn-ghost w-full" onClick={onClose}>Kapat</button>
        </>)}
      </form>
    </div>
  );
}
