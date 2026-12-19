"use strict";
// OTCC Explorer: a static page over exports/otcc.json. No network calls besides loading that file.

const LABELS = {
  "iec62443-2-1": "IEC 62443-2-1 (draft)", "iec62443-3-2": "IEC 62443-3-2", "iec62443-3-3": "IEC 62443-3-3",
  "nist-sp800-53r4": "NIST SP 800-53r4 / 800-82r2", "nist-csf-1.1": "NIST CSF 1.1", "nog-104": "NOG 104",
  "nerc-cip-v6": "NERC CIP v6", "doe-c2m2": "DOE C2M2",
  "nist-sp800-53r5": "NIST SP 800-53r5 (800-82r3 overlay)", "nist-csf-2.0": "NIST CSF 2.0",
};
const ORDER = Object.keys(LABELS);

const T = {
  en: {
    title: "OTCC Explorer", subtitle: "NCA OTCC-1:2022 controls mapped to IEC 62443 and NIST. Unofficial.",
    searchPh: "Search a topic, an OTCC ID, or a standard ID such as SR 5.1 or CM-8",
    domain: "Domain", subdomain: "Subdomain", level: "Facility level", standard: "Standard", source: "Mapping source",
    all: "All", any: "Any", l1: "Level 1 (most critical)", l2: "Level 2", l3: "Level 3",
    both: "Official and inferred", official: "Official (NCA annex)", inferred: "Inferred (this project)",
    reset: "Reset", export: "Export to Excel (CSV)", pick: "Pick a control to see its mappings.",
    count: (n) => `${n} controls`, levels: "Levels", sub: "Subcontrol of", main: "Main control",
    subcontrols: "Subcontrols", noMap: "No mapping for this control.", conf: "Confidence",
    offTitle: "Official mapping (NCA Mapping Annex)", infTitle: "Inferred mapping (not from the NCA)",
    disclaimer: "Unofficial and not endorsed by the NCA. Titles are short paraphrases, not the official control text; the Arabic OTCC document is binding. Inferred mappings are this project's analysis, not the NCA's.",
    officialLink: "Official OTCC documents", lang: "العربية", loadErr: "Could not load the data file.",
    titlesNote: "Control titles are in English.",
  },
  ar: {
    title: "مستكشف OTCC", subtitle: "ضوابط OTCC-1:2022 من الهيئة الوطنية للأمن السيبراني مربوطة بـ IEC 62443 وNIST. غير رسمي.",
    searchPh: "ابحث بموضوع أو رقم ضابط أو رقم معيار مثل SR 5.1 أو CM-8",
    domain: "المكون الأساسي", subdomain: "المكون الفرعي", level: "مستوى المنشأة", standard: "المعيار", source: "مصدر الربط",
    all: "الكل", any: "أي معيار", l1: "المستوى 1 (الأعلى حساسية)", l2: "المستوى 2", l3: "المستوى 3",
    both: "الرسمي والمستنتج", official: "رسمي (ملحق الهيئة)", inferred: "مستنتج (من المشروع)",
    reset: "مسح الفلاتر", export: "تصدير لـ Excel (CSV)", pick: "اختر ضابط عشان تشوف الربط حقه.",
    count: (n) => `${n} ضابط`, levels: "المستويات", sub: "ضابط فرعي من", main: "ضابط أساسي",
    subcontrols: "الضوابط الفرعية", noMap: "ما فيه ربط لهذا الضابط.", conf: "درجة الثقة",
    offTitle: "الربط الرسمي (ملحق المنهجية والمواءمة)", infTitle: "الربط المستنتج (مو من الهيئة)",
    disclaimer: "غير رسمي وما له علاقة بالهيئة. عناوين الضوابط مختصرة بصياغة المشروع، والنص العربي في وثيقة الهيئة هو المعتمد. الربط المستنتج تحليل من المشروع، مو من الهيئة.",
    officialLink: "وثائق OTCC الرسمية", lang: "English", loadErr: "ما قدرت أحمّل ملف البيانات.",
    titlesNote: "عناوين الضوابط بالإنجليزي.",
  },
};

// localStorage can be missing or blocked (private mode, pages opened from disk).
const store = {
  get(k) { try { return window.localStorage.getItem(k); } catch (_) { return null; } },
  set(k, v) { try { window.localStorage.setItem(k, v); } catch (_) { /* not saved */ } },
};
const state = { lang: store.get("otcc-lang") || "en", controls: [], byId: {}, selected: null };
const $ = (id) => document.getElementById(id);
const t = (k) => T[state.lang][k];

function esc(s) {
  return String(s).replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
}
const norm = (s) => s.toLowerCase().replace(/\s+/g, " ").trim();
// "sr 5.1" matches "SR 5.1 (all)"; "cm-8" matches "CM-8 (2)" but not "CM-80".
function targetMatches(target, q) {
  const tt = norm(target);
  return tt === q || tt.startsWith(q + " ") || tt.startsWith(q + "(");
}

async function load() {
  for (const url of ["otcc.json", "../exports/otcc.json"]) {
    try {
      const r = await fetch(url);
      if (r.ok) return r.json();
    } catch (_) { /* try the next location */ }
  }
  throw new Error("no data");
}

function applyLang() {
  const L = state.lang;
  document.documentElement.lang = L;
  document.documentElement.dir = L === "ar" ? "rtl" : "ltr";
  document.querySelectorAll("[data-i18n]").forEach((el) => {
    const v = T[L][el.dataset.i18n === "official" && el.tagName === "A" ? "officialLink" : el.dataset.i18n];
    if (typeof v === "string") el.textContent = v;
  });
  document.querySelectorAll("[data-i18n-ph]").forEach((el) => { el.placeholder = T[L][el.dataset.i18nPh]; });
  $("lang").textContent = t("lang");
  render();
}

function fillSelects() {
  const domains = new Map(), subs = new Map(), fws = new Set();
  for (const c of state.controls) {
    domains.set(c.domain_id, c.domain);
    subs.set(c.subdomain_id, { name: c.subdomain, d: c.domain_id });
    c.mappings.forEach((m) => fws.add(m.framework));
  }
  for (const [id, name] of domains) $("domain").add(new Option(`${id} ${name}`, id));
  for (const [id, s] of subs) { const o = new Option(`${id} ${s.name}`, id); o.dataset.d = s.d; $("subdomain").add(o); }
  ORDER.filter((f) => fws.has(f)).forEach((f) => $("framework").add(new Option(LABELS[f], f)));
}

function filtered() {
  const q = norm($("q").value), d = $("domain").value, s = $("subdomain").value;
  const lv = $("level").value, fw = $("framework").value, src = $("source").value;
  return state.controls.filter((c) => {
    if (d && c.domain_id !== d) return false;
    if (s && c.subdomain_id !== s) return false;
    if (lv && !(c.levels || []).includes(Number(lv))) return false;
    const maps = c.mappings.filter((m) => (!src || m.source === src) && (!fw || m.framework === fw));
    if ((fw || src) && maps.length === 0) return false;
    if (!q) return true;
    if (c.id === q || norm(c.title).includes(q) || norm(c.subdomain).includes(q)) return true;
    return maps.some((m) => targetMatches(m.target, q));
  });
}

function render() {
  const rows = filtered();
  $("count").textContent = t("count")(rows.length);
  const list = $("list");
  list.innerHTML = "";
  let current = null;
  for (const c of rows) {
    if (c.subdomain_id !== current) {
      current = c.subdomain_id;
      const g = document.createElement("li");
      g.className = "group";
      g.textContent = `${c.subdomain_id} ${c.subdomain}`;
      list.appendChild(g);
    }
    const li = document.createElement("li");
    li.className = c.kind === "sub" ? "sub" : "main";
    li.setAttribute("role", "option");
    li.setAttribute("aria-selected", state.selected === c.id ? "true" : "false");
    li.innerHTML = `<span class="id">${esc(c.id)}</span><span>${esc(c.title)}<span class="lv">L${esc((c.levels || []).join(","))}</span></span>`;
    li.addEventListener("click", () => select(c.id));
    list.appendChild(li);
  }
  if (state.selected) showDetail(state.selected);
}

function mappingTable(c, source) {
  const fw = $("framework").value;
  const maps = c.mappings.filter((m) => m.source === source && (!fw || m.framework === fw));
  if (!maps.length) return "";
  const by = {};
  maps.forEach((m) => (by[m.framework] = by[m.framework] || []).push(m.target));
  const rows = ORDER.filter((f) => by[f]).map((f) =>
    `<tr><th>${esc(LABELS[f])}</th><td>${by[f].map((x) => `<span class="ref" title="${esc(x)}">${esc(x)}</span>`).join("")}</td></tr>`).join("");
  let extra = "";
  if (source === "inferred") {
    extra = `<p class="note">${esc(t("conf"))}: ${esc(maps[0].confidence)}${maps[0].note ? " · " + esc(maps[0].note) : ""}</p>`;
  }
  const title = source === "official" ? t("offTitle") : t("infTitle");
  return `<h3><span class="badge ${source === "inferred" ? "inf" : ""}">${esc(source)}</span>${esc(title)}</h3><table>${rows}</table>${extra}`;
}

function showDetail(id) {
  const c = state.byId[id];
  if (!c) return;
  const kids = state.controls.filter((x) => x.parent === c.id).map((x) => x.id);
  const kind = c.kind === "sub" ? `${t("sub")} ${c.parent}` : t("main");
  let html = `<h2><span class="id">${esc(c.id)}</span> ${esc(c.title)}</h2>
    <p class="meta">${esc(c.domain_id)} ${esc(c.domain)} › ${esc(c.subdomain_id)} ${esc(c.subdomain)}<br>
    ${esc(kind)} · ${esc(t("levels"))}: ${esc((c.levels || []).join(", "))}${kids.length ? ` · ${esc(t("subcontrols"))}: ${kids.map(esc).join(", ")}` : ""}</p>`;
  const body = mappingTable(c, "official") + mappingTable(c, "inferred");
  html += body || `<p class="hint">${esc(t("noMap"))}</p>`;
  if (state.lang === "ar") html += `<p class="note">${esc(t("titlesNote"))}</p>`;
  $("detail").innerHTML = html;
  $("detail").querySelectorAll(".ref").forEach((el) => el.addEventListener("click", () => {
    $("q").value = el.textContent.replace(/\s*\((all|ALL)\)$/, "");
    render();
  }));
}

function select(id) {
  state.selected = id;
  try { history.replaceState(null, "", "#" + id); } catch (_) { /* file:// in some browsers */ }
  render();
  if (window.matchMedia("(max-width: 760px)").matches) $("detail").scrollIntoView({ behavior: "smooth" });
}

function exportCsv() {
  const fw = $("framework").value, src = $("source").value;
  const head = ["otcc_id", "kind", "domain", "subdomain", "title", "levels", "source", "framework", "target", "confidence"];
  const lines = [head];
  for (const c of filtered()) {
    const base = [c.id, c.kind, `${c.domain_id} ${c.domain}`, `${c.subdomain_id} ${c.subdomain}`, c.title, (c.levels || []).join(";")];
    const maps = c.mappings.filter((m) => (!src || m.source === src) && (!fw || m.framework === fw));
    if (!maps.length) lines.push([...base, "", "", "", ""]);
    maps.forEach((m) => lines.push([...base, m.source, LABELS[m.framework] || m.framework, m.target, m.confidence]));
  }
  const csv = lines.map((r) => r.map((v) => `"${String(v).replace(/"/g, '""')}"`).join(",")).join("\r\n");
  // BOM so Excel opens the file as UTF-8.
  const blob = new Blob(["\ufeff" + csv], { type: "text/csv;charset=utf-8" });
  const a = document.createElement("a");
  a.href = URL.createObjectURL(blob);
  a.download = "otcc-filtered.csv";
  a.click();
  URL.revokeObjectURL(a.href);
}

function wire() {
  ["q", "level", "framework", "source"].forEach((id) => $(id).addEventListener("input", render));
  $("domain").addEventListener("input", () => {
    const d = $("domain").value;
    [...$("subdomain").options].forEach((o) => { o.hidden = !!(d && o.dataset.d && o.dataset.d !== d); });
    $("subdomain").value = "";
    render();
  });
  $("subdomain").addEventListener("input", render);
  $("reset").addEventListener("click", () => {
    ["q", "domain", "subdomain", "level", "framework", "source"].forEach((id) => ($(id).value = ""));
    [...$("subdomain").options].forEach((o) => (o.hidden = false));
    render();
  });
  $("export").addEventListener("click", exportCsv);
  $("lang").addEventListener("click", () => {
    state.lang = state.lang === "en" ? "ar" : "en";
    store.set("otcc-lang", state.lang);
    applyLang();
  });
}

load().then((data) => {
  state.controls = data.controls;
  data.controls.forEach((c) => (state.byId[c.id] = c));
  fillSelects();
  wire();
  const hash = decodeURIComponent(location.hash.slice(1));
  if (state.byId[hash]) state.selected = hash;
  applyLang();
}).catch(() => { $("list").innerHTML = `<li>${esc(t("loadErr"))}</li>`; });
