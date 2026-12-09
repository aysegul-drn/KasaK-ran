import { useCallback, useEffect, useState } from "react";
import { api, hasToken, setToken } from "./api";
import Login from "./components/Login";
import Dashboard from "./components/Dashboard";
import PhoneFeed from "./components/PhoneFeed";
import PhaseBoard from "./components/PhaseBoard";
import AuditLog from "./components/AuditLog";

const TABS = [["panel", "Panel", "▦"], ["fazlar", "Fazlar", "✓"], ["audit", "Denetim", "🛡"]];

export default function App() {
  const [authed, setAuthed] = useState(hasToken());
  const [tab, setTab] = useState("panel");
  const [cfg, setCfg] = useState(null);
  const [notes, setNotes] = useState([]);

  useEffect(() => { api.config().then(setCfg).catch(() => {}); }, []);

  const poll = useCallback(async () => {
    try {
      const last = notes.length ? notes[notes.length - 1].id : 0;
      const n = await api.notes(last);
      if (n.length) setNotes((o) => [...o, ...n].slice(-30));
    } catch (e) { if (e.status === 401) setAuthed(false); }
  }, [notes]);
  useEffect(() => { if (!authed) return; poll(); const t = setInterval(poll, 2000); return () => clearInterval(t); }, [authed, poll]);

  if (!authed) return <Login onDone={() => setAuthed(true)} />;
  const logout = () => { setToken(""); setAuthed(false); setNotes([]); };

  return (
    <div className="mx-auto flex min-h-screen max-w-6xl flex-col px-3 pb-24 pt-3 md:px-6 md:pb-8">
      <header className="mb-4 flex items-center justify-between rounded-2xl bg-brand-900 px-4 py-3 text-white">
        <div><h1 className="text-base font-bold md:text-lg">Muhasebe Veri Aktarım</h1><p className="text-xs text-white/70">SFTP • çift aşamalı OTP • denetim izi</p></div>
        <nav className="hidden gap-1 md:flex">
          {TABS.map(([k, l]) => <button key={k} onClick={() => setTab(k)} className={`rounded-lg px-3 py-1.5 text-sm ${tab === k ? "bg-white/20 font-semibold" : "text-white/70 hover:bg-white/10"}`}>{l}</button>)}
          <button onClick={logout} className="rounded-lg px-3 py-1.5 text-sm text-white/70 hover:bg-white/10">Çıkış</button>
        </nav>
        <button onClick={logout} className="text-sm text-white/80 md:hidden">Çıkış</button>
      </header>

      <main className="grid flex-1 gap-4 md:grid-cols-[1fr_300px]">
        <section className="min-w-0">
          {tab === "panel" && <Dashboard cfg={cfg} onUnauth={logout} />}
          {tab === "fazlar" && <PhaseBoard />}
          {tab === "audit" && <AuditLog />}
        </section>
        <aside className="md:sticky md:top-4 md:self-start"><PhoneFeed notes={notes} /></aside>
      </main>

      <nav className="fixed inset-x-0 bottom-0 z-20 grid grid-cols-3 border-t border-slate-200 bg-white/95 pb-[env(safe-area-inset-bottom)] backdrop-blur dark:border-slate-800 dark:bg-slate-900/95 md:hidden">
        {TABS.map(([k, l, i]) => <button key={k} onClick={() => setTab(k)} className={`py-3 text-xs ${tab === k ? "font-bold text-brand-600" : "text-slate-500"}`}><div className="text-lg">{i}</div>{l}</button>)}
      </nav>
    </div>
  );
}
