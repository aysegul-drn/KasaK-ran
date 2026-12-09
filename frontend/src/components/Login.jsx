import { useState } from "react";
import { api, setToken } from "../api";

export default function Login({ onDone }) {
  const [u, setU] = useState("admin"), [p, setP] = useState(""), [err, setErr] = useState(""), [busy, setBusy] = useState(false);
  const go = async (e) => {
    e.preventDefault(); setBusy(true); setErr("");
    try { const r = await api.login(u, p); setToken(r.token); onDone(); }
    catch (x) { setErr(x.message); } finally { setBusy(false); }
  };
  return (
    <div className="grid min-h-screen place-items-center bg-gradient-to-br from-brand-900 to-brand-600 p-4">
      <form onSubmit={go} className="card w-full max-w-sm animate-pop space-y-4 p-6">
        <div className="text-center"><div className="text-4xl">🔐</div><h1 className="mt-2 text-xl font-bold">Muhasebe Veri Aktarım</h1><p className="text-sm text-slate-500">Güvenli giriş</p></div>
        <input className="input" value={u} onChange={(e) => setU(e.target.value)} placeholder="Kullanıcı adı" autoComplete="username" />
        <input className="input" type="password" value={p} onChange={(e) => setP(e.target.value)} placeholder="Parola" autoComplete="current-password" autoFocus />
        {err && <p role="alert" className="rounded-lg bg-red-50 p-2 text-sm text-red-700 dark:bg-red-950 dark:text-red-300">{err}</p>}
        <button className="btn-primary w-full" disabled={busy || !p}>{busy ? "Giriş yapılıyor…" : "Giriş yap"}</button>
      </form>
    </div>
  );
}
