import { useEffect, useState } from "react";
import { api } from "../api";

export default function AuditLog() {
  const [d, setD] = useState(null);
  const load = () => api.audit().then(setD);
  useEffect(() => { load(); }, []);
  if (!d) return <div className="card h-40 animate-pulse" />;
  return (
    <div className="card">
      <div className="mb-3 flex flex-wrap items-center justify-between gap-2">
        <h2 className="font-bold">Denetim izi (değiştirilemez)</h2>
        <span className={`rounded-full px-3 py-1 text-xs font-semibold ${d.chain.ok ? "bg-emerald-100 text-emerald-700" : "bg-red-100 text-red-700"}`}>{d.chain.ok ? `✓ Zincir sağlam (${d.chain.checked})` : `✗ Bozulma: #${d.chain.broken_at}`}</span>
      </div>
      <div className="overflow-x-auto"><table className="w-full min-w-[640px] text-left text-xs">
        <thead className="text-slate-500"><tr><th className="p-2">Zaman (UTC)</th><th>Kullanıcı</th><th>IP</th><th>Eylem</th><th>Detay</th><th>Hash</th></tr></thead>
        <tbody>{d.rows.map((r) => (
          <tr key={r.id} className="border-t border-slate-100 align-top dark:border-slate-800">
            <td className="whitespace-nowrap p-2">{r.ts.replace("T", " ")}</td><td>{r.user}</td><td>{r.ip}</td>
            <td><span className={`rounded px-1.5 py-0.5 font-semibold ${/FAIL|LOCK|WRONG|REJECT/.test(r.action) ? "bg-red-100 text-red-700" : "bg-slate-100 text-slate-700 dark:bg-slate-800 dark:text-slate-200"}`}>{r.action}</span></td>
            <td className="max-w-xs break-words">{r.detail}</td><td className="font-mono text-slate-400">{r.hash}</td></tr>))}</tbody></table></div>
      <button className="btn-ghost mt-3" onClick={load}>Yenile</button>
    </div>
  );
}
