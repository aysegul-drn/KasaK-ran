import { useEffect, useRef } from "react";
const COLORS = { otp: "bg-blue-50 border-blue-200 dark:bg-blue-950 dark:border-blue-900", success: "bg-emerald-50 border-emerald-200 dark:bg-emerald-950 dark:border-emerald-900", danger: "bg-red-50 border-red-200 dark:bg-red-950 dark:border-red-900", info: "bg-slate-50 border-slate-200 dark:bg-slate-800 dark:border-slate-700" };

export default function PhoneFeed({ notes }) {
  const end = useRef(null);
  useEffect(() => { end.current?.scrollIntoView({ behavior: "smooth", block: "nearest" }); }, [notes.length]);
  return (
    <div className="mx-auto w-full max-w-[300px] rounded-[2rem] border-4 border-slate-800 bg-white p-3 shadow-xl dark:border-slate-600 dark:bg-slate-900">
      <div className="mx-auto mb-2 h-1.5 w-16 rounded-full bg-slate-300 dark:bg-slate-700" />
      <p className="mb-2 text-center text-xs font-semibold text-slate-500">📱 Canlı bildirimler</p>
      <div className="max-h-72 space-y-2 overflow-y-auto pr-1 md:max-h-[420px]" aria-live="polite">
        {!notes.length && <p className="py-8 text-center text-xs text-slate-400">Henüz bildirim yok</p>}
        {notes.map((n) => (
          <div key={n.id} className={`animate-pop rounded-xl border p-2.5 text-xs ${COLORS[n.level] || COLORS.info}`}>
            <div className="flex justify-between font-semibold"><span>{n.title}</span><span className="font-normal text-slate-400">{new Date(n.ts + "Z").toLocaleTimeString("tr-TR", { hour: "2-digit", minute: "2-digit", second: "2-digit" })}</span></div>
            <p className="mt-0.5 break-words">{n.body}</p>
          </div>))}
        <div ref={end} />
      </div>
    </div>
  );
}
