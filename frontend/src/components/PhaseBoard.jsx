import { useEffect, useState } from "react";
import { api } from "../api";

export default function PhaseBoard() {
  const [ph, setPh] = useState(null);
  useEffect(() => { api.phases().then(setPh); }, []);
  if (!ph) return <div className="card h-40 animate-pulse" />;
  const done = ph.filter((p) => p.done).length, pct = Math.round((done / 18) * 100);
  const toggle = async (n) => { setPh((o) => o.map((p) => (p.n === n ? { ...p, done: !p.done } : p))); try { await api.togglePhase(n); } catch { api.phases().then(setPh); } };
  const groups = {}; ph.forEach((p) => (groups[`${p.hafta}. Hafta – ${p.gun}`] ||= []).push(p));
  return (
    <div className="space-y-4">
      <div className="card"><div className="mb-2 flex justify-between text-sm font-semibold"><span>Proje ilerlemesi</span><span>{done}/18 • %{pct}</span></div>
        <div className="h-2.5 rounded-full bg-slate-200 dark:bg-slate-700"><div className="h-full rounded-full bg-emerald-500 transition-all" style={{ width: pct + "%" }} /></div></div>
      {Object.entries(groups).map(([g, items]) => (
        <div key={g} className="card"><h3 className="mb-2 text-sm font-bold text-brand-600">{g}</h3>
          <ul className="space-y-1">{items.map((p) => (
            <li key={p.n}><label className="flex cursor-pointer items-start gap-3 rounded-xl p-2 hover:bg-slate-50 dark:hover:bg-slate-800">
              <input type="checkbox" className="mt-1 h-5 w-5 accent-emerald-600" checked={p.done} onChange={() => toggle(p.n)} />
              <span className={p.done ? "text-slate-400 line-through" : ""}><b>Faz {p.n}:</b> {p.baslik}<span className="block text-xs text-slate-500">{p.kabul}</span></span>
            </label></li>))}</ul></div>))}
    </div>
  );
}
