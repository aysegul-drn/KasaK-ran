// VITE_API_URL: web'de boş (aynı sunucu), APK'da PC'nin LAN IP'si (build-apk betiği doldurur)
const BASE = import.meta.env.VITE_API_URL || "";
let token = sessionStorage.getItem("tk") || "";
export const setToken = (t) => { token = t; t ? sessionStorage.setItem("tk", t) : sessionStorage.removeItem("tk"); };
export const hasToken = () => !!token;

async function req(path, opts = {}) {
  const r = await fetch(BASE + path, { ...opts, headers: { "Content-Type": "application/json", ...(token ? { Authorization: "Bearer " + token } : {}) } });
  let data = null; try { data = await r.json(); } catch {}
  if (!r.ok) {
    const d = data?.detail;
    if (r.status === 401 && d?.code === "UNAUTH") setToken("");
    throw Object.assign(new Error(typeof d === "string" ? d : d?.message || "Beklenmeyen hata"), { status: r.status, detail: d });
  }
  return data;
}
export const api = {
  login: (username, password) => req("/api/auth/login", { method: "POST", body: JSON.stringify({ username, password }) }),
  config: () => req("/api/config"),
  stats: () => req("/api/stats"),
  start: () => req("/api/transfers", { method: "POST" }),
  list: () => req("/api/transfers"),
  verify: (id, code) => req(`/api/transfers/${id}/verify`, { method: "POST", body: JSON.stringify({ code }) }),
  audit: () => req("/api/audit"),
  notes: (after) => req("/api/notifications?after=" + after),
  phases: () => req("/api/phases"),
  togglePhase: (n) => req("/api/phases/" + n, { method: "POST" }),
  dev: (a, tid = "") => req(`/api/dev/${a}?tid=${tid}`, { method: "POST" }),
  async excel(id) {
    const r = await fetch(`${BASE}/api/transfers/${id}/excel`, { headers: { Authorization: "Bearer " + token } });
    if (!r.ok) throw new Error("İndirilemedi");
    const url = URL.createObjectURL(await r.blob());
    const a = Object.assign(document.createElement("a"), { href: url, download: `aktarim_${id.slice(0, 8)}.xlsx` });
    a.click(); URL.revokeObjectURL(url);
  },
};
