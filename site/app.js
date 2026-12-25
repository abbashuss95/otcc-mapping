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
    searchPhMid: "Search a topic, OTCC ID or SR 5.1", searchPhMid2: "Topic, OTCC ID or SR 5.1", searchPhShort: "Topic or ID",
    domain: "Domain", subdomain: "Subdomain", level: "Facility level", standard: "Standard", source: "Mapping source",
    all: "All", any: "Any", l1: "Level 1 (most critical)", l2: "Level 2", l3: "Level 3",
    both: "Official and inferred", official: "Official (NCA annex)", inferred: "Inferred (this project)",
    reset: "Reset", export: "Export to Excel (CSV)", copy: "Copy for Excel",
    copied: (n) => `Copied ${n} rows. Paste into Excel.`, copyFail: "Copy was blocked by the browser.", pick: "Pick a control to see its mappings.",
    count: (n) => `${n} controls`, levels: "Levels", sub: "Subcontrol of", main: "Main control",
    subcontrols: "Subcontrols", noMap: "No mapping for this control.", conf: "Confidence",
    offTitle: "Official mapping (NCA Mapping Annex)", infTitle: "Inferred mapping (not from the NCA)",
    disclaimer: "Unofficial and not endorsed by the NCA. Titles are short paraphrases, not the official control text; the Arabic OTCC document is binding. Inferred mappings are this project's analysis, not the NCA's.",
    officialLink: "Official OTCC documents", lang: "العربية", loadErr: "Could not load the data file.",
    titlesNote: "Control titles are in English.", try: "Try:",
  },
  ar: {
    title: "مستكشف OTCC", subtitle: "ضوابط OTCC-1:2022 من الهيئة الوطنية للأمن السيبراني مربوطة بـ IEC 62443 وNIST. غير رسمي.",
    searchPh: "ابحث بموضوع أو رقم ضابط أو رقم معيار مثل SR 5.1 أو CM-8",
    searchPhMid: "ابحث بموضوع أو رقم ضابط أو معيار", searchPhMid2: "موضوع أو رقم ضابط أو معيار", searchPhShort: "موضوع أو رقم",
    domain: "المكون الأساسي", subdomain: "المكون الفرعي", level: "مستوى المنشأة", standard: "المعيار", source: "مصدر الربط",
    all: "الكل", any: "أي معيار", l1: "المستوى 1 (الأعلى حساسية)", l2: "المستوى 2", l3: "المستوى 3",
    both: "الرسمي والمستنتج", official: "رسمي (ملحق الهيئة)", inferred: "مستنتج (من المشروع)",
    reset: "مسح الفلاتر", export: "تصدير لـ Excel (CSV)", copy: "نسخ لـ Excel",
    copied: (n) => `تم نسخ ${n} صف. الصقها في Excel.`, copyFail: "المتصفح منع النسخ.", pick: "اختر ضابط عشان تشوف الربط حقه.",
    count: (n) => `${n} ضابط`, levels: "المستويات", sub: "ضابط فرعي من", main: "ضابط أساسي",
    subcontrols: "الضوابط الفرعية", noMap: "ما فيه ربط لهذا الضابط.", conf: "درجة الثقة",
    offTitle: "الربط الرسمي (ملحق المنهجية والمواءمة)", infTitle: "الربط المستنتج (مو من الهيئة)",
    disclaimer: "غير رسمي وما له علاقة بالهيئة. عناوين الضوابط مختصرة بصياغة المشروع، والنص العربي في وثيقة الهيئة هو المعتمد. الربط المستنتج تحليل من المشروع، مو من الهيئة.",
    officialLink: "وثائق OTCC الرسمية", lang: "English", loadErr: "ما قدرت أحمّل ملف البيانات.",
    titlesNote: "عناوين الضوابط بالإنجليزي، وأسماء المكونات بالعربي من أداة الهيئة.", try: "جرّب:",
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
// Lower-case, collapse spaces, and fold Arabic letter variants so "الاصول" finds "الأصول".
const norm = (s) => String(s).toLowerCase()
  .replace(/[\u064B-\u0652\u0640]/g, "").replace(/[أإآ]/g, "ا").replace(/ة/g, "ه").replace(/ى/g, "ي")
  .replace(/\s+/g, " ").trim();
// Domain and subdomain names in the current language (Arabic names come from the NCA tool).
const dn = (c) => (state.lang === "ar" && c.domain_ar) || c.domain;
const sn = (c) => (state.lang === "ar" && c.subdomain_ar) || c.subdomain;
// Example searches shown under the search box, so a first-time visitor knows what to type.
const TRIES = {
  en: ["SR 5.1", "inventory", "remote", "CM-8", "backup"],
  ar: ["SR 5.1", "إدارة الأصول", "النسخ الاحتياطية", "remote", "CM-8"],
};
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
  fitPlaceholder();
  $("lang").textContent = t("lang");
  labelSelects();
  renderTries();
  render();
}

// A placeholder can't wrap, so on narrow screens use the longest wording that fits the box.
function fitPlaceholder() {
  const el = $("q");
  const cs = getComputedStyle(el);
  const room = el.clientWidth - parseFloat(cs.paddingLeft || 0) - parseFloat(cs.paddingRight || 0) - 24;
  let ctx = null;
  try { ctx = document.createElement("canvas").getContext("2d"); } catch (_) { /* no canvas */ }
  const fits = (txt) => {
    if (!ctx || !(room > 0)) return true;
    ctx.font = `${cs.fontWeight} ${cs.fontSize} ${cs.fontFamily}`;
    return ctx.measureText(txt).width <= room;
  };
  const options = ["searchPh", "searchPhMid", "searchPhMid2", "searchPhShort"].map((k) => t(k));
  el.placeholder = options.find(fits) || options[options.length - 1];
  el.setAttribute("aria-label", options[0]);
}

function renderTries() {
  const box = $("tries");
  if (!box) return;
  box.innerHTML = `<span>${esc(t("try"))}</span>`;
  TRIES[state.lang].forEach((q) => {
    const b = document.createElement("button");
    b.type = "button";
    b.className = "chip";
    b.textContent = q;
    b.addEventListener("click", () => { $("q").value = q; render(); });
    box.appendChild(b);
  });
}

function labelSelects() {
  const first = {};
  state.controls.forEach((c) => { first[c.domain_id] ??= c; first[c.subdomain_id] ??= c; });
  [...$("domain").options].forEach((o) => { if (o.value) o.textContent = `${o.value} ${dn(first[o.value])}`; });
  [...$("subdomain").options].forEach((o) => { if (o.value) o.textContent = `${o.value} ${sn(first[o.value])}`; });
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
    if (norm(c.subdomain_ar || "").includes(q) || norm(c.domain_ar || "").includes(q)) return true;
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
      g.innerHTML = `<span class="id">${esc(c.subdomain_id)}</span> <bdi>${esc(sn(c))}</bdi>`;
      list.appendChild(g);
    }
    const li = document.createElement("li");
    li.className = c.kind === "sub" ? "sub" : "main";
    li.setAttribute("role", "option");
    li.setAttribute("aria-selected", state.selected === c.id ? "true" : "false");
    li.innerHTML = `<span class="id">${esc(c.id)}</span><span><bdi>${esc(c.title)}</bdi> <span class="lv" dir="ltr">L${esc((c.levels || []).join(","))}</span></span>`;
    li.addEventListener("click", () => select(c.id));
    list.appendChild(li);
  }
  // Keep the detail panel in step with the filters: drop a selection the filters now hide.
  if (state.selected && !rows.some((c) => c.id === state.selected)) {
    state.selected = null;
    $("detail").innerHTML = `<p class="hint">${esc(t("pick"))}</p>`;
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
    `<tr><th><bdi>${esc(LABELS[f])}</bdi></th><td>${by[f].map((x) => `<span class="ref" title="${esc(x)}">${esc(x)}</span>`).join("")}</td></tr>`).join("");
  let extra = "";
  if (source === "inferred") {
    extra = `<p class="note">${esc(t("conf"))}: <bdi>${esc(maps[0].confidence)}</bdi>${maps[0].note ? ` · <bdi>${esc(maps[0].note)}</bdi>` : ""}</p>`;
  }
  const title = source === "official" ? t("offTitle") : t("infTitle");
  return `<h3><span class="badge ${source === "inferred" ? "inf" : ""}">${esc(source)}</span>${esc(title)}</h3><table>${rows}</table>${extra}`;
}

function showDetail(id) {
  const c = state.byId[id];
  if (!c) return;
  const kids = state.controls.filter((x) => x.parent === c.id).map((x) => x.id);
  // IDs such as 2-1-1 sit in an LTR span, or an RTL page shows them as 1-1-2.
  const num = (x) => `<span class="num" dir="ltr">${esc(x)}</span>`;
  const kind = c.kind === "sub" ? `${esc(t("sub"))} ${num(c.parent)}` : esc(t("main"));
  let html = `<h2><span class="id">${esc(c.id)}</span> <bdi>${esc(c.title)}</bdi></h2>
    <p class="meta">${num(c.domain_id)} <bdi>${esc(dn(c))}</bdi> › ${num(c.subdomain_id)} <bdi>${esc(sn(c))}</bdi><br>
    ${kind} · ${esc(t("levels"))}: ${num((c.levels || []).join(", "))}${kids.length ? ` · ${esc(t("subcontrols"))}: ${kids.map(num).join(", ")}` : ""}</p>`;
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

function exportRows() {
  const fw = $("framework").value, src = $("source").value;
  const rows = [["otcc_id", "kind", "domain", "subdomain", "title", "levels", "source", "framework", "target", "confidence"]];
  for (const c of filtered()) {
    const base = [c.id, c.kind, `${c.domain_id} ${c.domain}`, `${c.subdomain_id} ${c.subdomain}`, c.title, (c.levels || []).join(";")];
    const maps = c.mappings.filter((m) => (!src || m.source === src) && (!fw || m.framework === fw));
    if (!maps.length) rows.push([...base, "", "", "", ""]);
    maps.forEach((m) => rows.push([...base, m.source, LABELS[m.framework] || m.framework, m.target, m.confidence]));
  }
  return rows;
}

function exportCsv() {
  const csv = exportRows().map((r) => r.map((v) => `"${String(v).replace(/"/g, '""')}"`).join(",")).join("\r\n");
  // BOM so Excel opens the file as UTF-8.
  const blob = new Blob(["\ufeff" + csv], { type: "text/csv;charset=utf-8" });
  const a = document.createElement("a");
  a.href = URL.createObjectURL(blob);
  a.download = "otcc-filtered.csv";
  a.click();
  setTimeout(() => URL.revokeObjectURL(a.href), 1000);
}

// Tab-separated text pastes straight into Excel or Google Sheets cells.
async function copyTsv() {
  const rows = exportRows();
  const tsv = rows.map((r) => r.map((v) => String(v).replace(/[\t\r\n]+/g, " ")).join("\t")).join("\n");
  try {
    await navigator.clipboard.writeText(tsv);
    $("count").textContent = t("copied")(rows.length - 1);
  } catch (_) {
    $("count").textContent = t("copyFail");
  }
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
  $("copy").addEventListener("click", copyTsv);
  // Embedded viewers (for example a sandboxed frame) can block file downloads: offer copy only there.
  if (window.self !== window.top) $("export").hidden = true;
  window.addEventListener("resize", fitPlaceholder);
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
