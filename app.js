{
const PROFILES = { tatiana: { name: "Татьяна", ini: "Т", cls: "t" }, valery: { name: "Валерий", ini: "В", cls: "v" } };
let DATA = null, me = null, run = null;
const app = document.getElementById("app");
const esc = s => String(s ?? "").replace(/[&<>"']/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
const shuffle = a => { a = [...a]; for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; };
const ls = { get(k, d) { try { const v = localStorage.getItem(k); return v ? JSON.parse(v) : d; } catch (e) { return d; } }, set(k, v) { try { localStorage.setItem(k, JSON.stringify(v)); } catch (e) {} } };
const P = () => ls.get("efp-" + me, { videos: {}, ex: {}, mistakes: {}, log: [] });
const saveP = p => ls.set("efp-" + me, p);
const colorize = s => esc(s).replace(/\b(am|is|are|Am|Is|Are|I'm|isn't|aren't)\b/g, '<span class="v">$1</span>').replace(/\b(not)\b/g, '<span class="n">$1</span>');

// ---------- audio ----------
let cur = null;
function play(text) {
  const f = DATA.audio[text] || DATA.audio[String(text).trim()];
  try { if (cur) cur.pause(); } catch (e) {}
  if (f) { cur = new Audio(f); cur.play().catch(() => speak(text)); } else speak(text);
}
function speak(t) { try { const s = speechSynthesis; s.cancel(); const u = new SpeechSynthesisUtterance(t); u.lang = "en-US"; u.rate = .8; s.speak(u); } catch (e) {} }

// ---------- stats queue ----------
function track(ev) {
  const q = ls.get("efp-queue", []); q.push(Object.assign({ ts: new Date().toISOString(), user: PROFILES[me].name }, ev)); ls.set("efp-queue", q.slice(-2000)); flush();
}
let flushing = false;
async function flush() {
  if (!window.STATS_URL || flushing || !navigator.onLine) return;
  const q = ls.get("efp-queue", []); if (!q.length) return;
  flushing = true;
  try {
    const batch = q.slice(0, 50);
    await fetch(window.STATS_URL, { method: "POST", mode: "no-cors", headers: { "Content-Type": "text/plain" }, body: JSON.stringify(batch) });
    ls.set("efp-queue", ls.get("efp-queue", []).slice(batch.length));
  } catch (e) {} finally { flushing = false; }
  if (ls.get("efp-queue", []).length) setTimeout(flush, 1500);
}
window.addEventListener("online", flush);

// ---------- helpers ----------
const lessonOf = exId => DATA.lessons.find(l => l.exercises.some(e => e.id === exId));
const exById = id => { for (const l of DATA.lessons) for (const e of l.exercises) if (e.id === id) return e; };
const starStr = n => "⭐".repeat(n) + '<span style="opacity:.25">' + "⭐".repeat(3 - n) + "</span>";
function lessonProgress(l, p) {
  const total = l.videos.length + l.exercises.length;
  const done = l.videos.filter(v => p.videos[v.id]).length + l.exercises.filter(e => (p.ex[e.id] || {}).stars > 0).length;
  return { done, total, pct: Math.round(done / total * 100) };
}
const isMix = id => id === "mistakes" || id === "review";
function mistakesList(p) { return Object.entries(p.mistakes).filter(([, m]) => m.count > 0); }
function toast(t) { const d = document.createElement("div"); d.className = "toast"; d.textContent = t; document.body.appendChild(d); setTimeout(() => d.remove(), 2200); }

function shell(inner, tab) {
  const p = P(), mc = mistakesList(p).length;
  const pr = PROFILES[me];
  app.innerHTML = `<div class="wrap"><div class="top"><h1>English 🇬🇧</h1><button class="me" data-go="profile"><span class="ava ${pr.cls}">${pr.ini}</span>${pr.name}</button></div>${inner}</div>
  <nav class="tabs">${[["home", "🗺️", "Уроки"], ["dict", "📚", "Словарь"], ["mistakes", "🎯", "Ошибки"], ["stats", "📊", "Успехи"]].map(([k, i, n]) =>
    `<button data-go="${k}" class="${tab === k ? "on" : ""}"><i>${i}</i>${n}${k === "mistakes" && mc ? `<span class="badge">${mc}</span>` : ""}</button>`).join("")}</nav>`;
}

// ---------- screens ----------
function pick() {
  app.innerHTML = `<div class="pick"><h1>Кто занимается?</h1><p>Выберите себя. У каждого свои успехи и свои упражнения.</p>
   ${Object.entries(PROFILES).map(([k, v]) => `<button class="who" data-me="${k}"><span class="ava ${v.cls}">${v.ini}</span><span>${v.name}<small>${lessonsDoneText(k)}</small></span></button>`).join("")}</div>`;
}
function lessonsDoneText(k) {
  const p = ls.get("efp-" + k, null); if (!p) return "Начать с урока 0";
  const n = Object.values(p.ex).filter(e => e.stars > 0).length; return `Пройдено упражнений: ${n}`;
}

function home() {
  const p = P();
  const stops = DATA.lessons.map(l => { const g = lessonProgress(l, p);
    return `<button class="stop ${g.pct === 100 ? "done" : ""}" data-go="lesson-${l.id}"><span class="num">${g.pct === 100 ? "✓" : l.id}</span><span style="flex:1"><h2>${esc(l.title)}</h2><p>${esc(l.subtitle)}</p><span class="bar"><i style="width:${g.pct}%"></i></span></span></button>`; }).join("");
  const next = `<div class="stop locked"><span class="num">${DATA.lessons.length}</span><span><h2>Урок ${DATA.lessons.length}</h2><p>Скоро появится 🔒</p></span></div>`;
  const mc = mistakesList(p).length, rv = reviewItems(p).length;
  shell(`${rv ? `<button class="ex" data-go="review" style="border:3px solid var(--v)"><span class="ic">🔁</span><span><b>Повторение дня: ${rv}</b><span>Ваши ошибки и слабые темы. 5 минут</span></span></button>` : ""}<div class="sec">ВАШ МАРШРУТ</div><div class="map"><div class="route"></div>${stops}${next}</div>
   ${mc ? `<button class="ex" data-go="mistakes"><span class="ic">🎯</span><span><b>Мои ошибки: ${mc}</b><span>Повторите то, что не получилось</span></span></button>` : ""}`, "home");
}

function lesson(id) {
  const l = DATA.lessons.find(x => x.id == id); if (!l) return home();
  const p = P();
  const icons = { build: "🧩", choose: "✅", listen: "👂" };
  shell(`<button class="back" data-go="home">← Все уроки</button><div class="h">${esc(l.title)}</div><p class="sub">${esc(l.subtitle)}</p>
   <div class="sec">1. ПОСМОТРИТЕ ВИДЕО</div>
   ${l.videos.map(v => `<button class="vid" data-video="${v.id}"><img src="${v.poster}" alt="" loading="lazy"><span><b>${esc(v.title)}</b><span>${{ grammar: "Грамматика", words: "Слова", story: "Мультик" }[v.kind]}</span></span><span class="ok">${p.videos[v.id] ? "✅" : "▶️"}</span></button>`).join("")}
   <div class="sec">2. СДЕЛАЙТЕ УПРАЖНЕНИЯ</div>
   ${l.exercises.map(e => { const r = p.ex[e.id] || {}; return `<button class="ex" data-go="ex-${e.id}"><span class="ic">${icons[e.type]}</span><span><b>${esc(e.title)}</b><span>${r.tries ? `Лучший результат: ${r.best}%` : `${e.items.length} заданий`}</span></span><span class="stars">${starStr(r.stars || 0)}</span></button>`; }).join("")}
   <div class="sec">3. СЛОВА УРОКА</div><button class="ex" data-go="dict-${l.id}"><span class="ic">📚</span><span><b>Словарь урока</b><span>${l.words.length} слов с озвучкой</span></span></button>`, "home");
}

function video(vid) {
  const l = DATA.lessons.find(x => x.videos.some(v => v.id === vid)); const v = l.videos.find(x => x.id === vid);
  const d = document.createElement("div"); d.className = "player";
  d.innerHTML = `<button class="close">✕ Закрыть</button><video src="${v.src}" poster="${v.poster}" controls autoplay playsinline preload="metadata"></video>`;
  document.body.appendChild(d);
  const el = d.querySelector("video"); let marked = false;
  el.addEventListener("timeupdate", () => { if (!marked && el.duration && el.currentTime / el.duration > 0.85) { marked = true; const p = P(); p.videos[vid] = true; saveP(p); track({ type: "video", lesson: l.title, item: v.title, correct: "" }); } });
  d.querySelector(".close").onclick = () => { el.pause(); d.remove(); route(); };
}

// ---------- exercises ----------
function startEx(exId, items, title) {
  const ex = exById(exId);
  run = { started: Date.now(), exId, ex: ex || { id: exId, title, type: "mixed", hint: "" }, items: items || shuffle(ex.items.map((it, i) => ({ it, i, type: ex.type, exId }))), i: 0, score: 0, answered: false, built: [], title: title || ex.title };
  showItem();
}
function showItem() {
  if (run.i >= run.items.length) return finishEx();
  const { it, type, exId } = run.items[run.i]; const ex = exById(exId);
  run.answered = false;
  const pct = Math.round(run.i / run.items.length * 100);
  let body = "";
  if (type === "choose") {
    if (!it._o) it._o = shuffle(it.options);
    body = `${it.say ? `<button class="spk" data-say="${esc(it.say)}" aria-label="Послушать">🔊</button>` : ""}<div class="task">${esc(ex.hint)}</div>
     ${it.emoji ? `<div class="emo">${it.emoji}</div>` : ""}<div class="q">${esc(it.q)}</div>${it.ru ? `<div class="qru">${esc(it.ru)}</div>` : ""}
     <div class="opts" style="${it._o.length <= 3 && Math.max(...it._o.map(o => o.length)) < 6 ? "grid-template-columns:repeat(" + it._o.length + ",1fr)" : ""}">${it._o.map(o => `<button class="opt" data-ans="${esc(o)}">${esc(o)}</button>`).join("")}</div><div class="fb" id="fb"></div>`;
  } else if (type === "listen") {
    if (!it._o) it._o = shuffle(it.options);
    body = `<div class="task">Послушайте и выберите, что прозвучало</div><button class="big-spk" data-say="${esc(it.say)}" aria-label="Послушать">🔊</button><div class="qru">можно слушать сколько угодно</div>
     <div class="opts">${it._o.map(o => `<button class="opt" data-ans="${esc(o)}">${esc(o)}</button>`).join("")}</div><div class="fb" id="fb"></div>`;
    setTimeout(() => play(it.say), 250);
  } else {
    const words = it.answer.split(" ");
    if (!it._t) it._t = shuffle(words.concat(it.extra || []).map((w, k) => ({ w, k })));
    const q = /\?\s*$/.test(it.ru) ? "?" : "."; it._q = q;
    const pool = it._t.filter(t => !run.built.includes(t));
    body = `<button class="spk" data-say="${esc(it.say)}">🔊</button><div class="task">Соберите фразу по-английски</div><div class="q">${esc(it.ru)}</div>
     <div class="slot">${run.built.length ? run.built.map((t, k) => `<button class="tile" data-b="${k}">${esc(t.w)}</button>`).join("") + `<b style="font-size:26px">${q}</b>` : '<span class="qru">нажимайте на слова по порядку</span>'}</div>
     <div class="tiles">${pool.map(t => `<button class="tile" data-p="${t.k}">${esc(t.w)}</button>`).join("")}</div><div class="fb" id="fb"></div>
     <div class="row"><button class="btn ghost" id="clr">Стереть</button><button class="btn" id="chk" ${run.built.length === words.length ? "" : "disabled"}>Проверить</button></div>`;
  }
  shell(`<button class="back" data-go="${isMix(run.exId) ? (run.exId === "review" ? "home" : "mistakes") : "lesson-" + lessonOf(run.exId).id}">← Выйти</button>
   <div class="prog"><span class="bar"><i style="width:${pct}%"></i></span><b>${run.i + 1} / ${run.items.length}</b></div>
   <div class="card">${body}</div>${ex.hint && type !== "choose" ? `<div class="hint">💡 ${esc(ex.hint)}</div>` : ""}`, "home");
}
function answer(ok, given, correctText) {
  if (run.answered) return; run.answered = true;
  const { it, i, exId, type } = run.items[run.i]; const ex = exById(exId); const l = lessonOf(exId);
  if (ok) run.score++;
  const p = P(); const key = exId + "#" + i, now = Date.now(), DAY = 864e5;
  p.items = p.items || {};
  const st = p.items[key] || { n: 0, ok: 0, streak: 0, run: 0, due: 0 };
  const newRun = st.run !== run.started;
  st.n++;
  if (ok) { st.ok++; if (newRun) st.streak++; st.due = now + DAY * [1, 2, 4, 8, 16][Math.min(Math.max(st.streak - 1, 0), 4)]; }
  else { st.streak = 0; st.due = now; }
  st.run = run.started; p.items[key] = st;
  if (!ok) p.mistakes[key] = { ex: exId, i, count: ((p.mistakes[key] || {}).count || 0) + 1, streak: 0, run: run.started };
  else if (p.mistakes[key]) {
    const m = p.mistakes[key];
    if (m.run !== run.started) { m.streak = (m.streak || 0) + 1; m.run = run.started; }
    if (m.streak >= 2) delete p.mistakes[key];
  }
  p.log.push({ t: Date.now(), topic: ex.topic, ok: ok ? 1 : 0 }); p.log = p.log.slice(-3000); saveP(p);
  track({ type: "answer", lesson: l.title, exercise: ex.title, topic: ex.topic, item: it.q || it.ru || it.say, answer: given, right: correctText, correct: ok ? 1 : 0, mode: run.exId === "mistakes" ? "ошибки" : run.exId === "review" ? "повторение" : "урок" });
  const fb = document.getElementById("fb"); fb.className = "fb " + (ok ? "ok" : "no");
  fb.innerHTML = ok ? "✓ Верно! " + colorize(correctText) : "Правильно так: " + colorize(correctText);
  if (it.say) play(it.say);
  const row = document.createElement("div"); row.className = "row"; row.innerHTML = '<button class="btn coral" id="nx">Дальше →</button>';
  document.querySelector(".card").appendChild(row);
  document.getElementById("nx").onclick = () => { run.i++; run.built = []; showItem(); };
  if (type === "build") { const c = document.getElementById("chk"); if (c) c.parentElement.remove(); }
}
function finishEx() {
  const tot = run.items.length, pct = Math.round(run.score / tot * 100), stars = pct >= 90 ? 3 : pct >= 70 ? 2 : pct >= 40 ? 1 : 0;
  const p = P();
  if (!isMix(run.exId)) { const r = p.ex[run.exId] || { best: 0, stars: 0, tries: 0 }; r.tries++; r.best = Math.max(r.best, pct); r.stars = Math.max(r.stars, stars); p.ex[run.exId] = r; saveP(p);
    track({ type: "result", lesson: lessonOf(run.exId).title, exercise: run.title, correct: pct + "%" }); }
  if (isMix(run.exId)) track({ type: "result", lesson: "", exercise: run.title, correct: pct + "%" });
  const back = isMix(run.exId) ? (run.exId === "review" ? "home" : "mistakes") : "lesson-" + lessonOf(run.exId).id;
  shell(`<div class="card done-card" style="margin-top:30px"><div class="emo">${stars === 3 ? "🏆" : stars >= 1 ? "🌟" : "💪"}</div><div class="q">${stars === 3 ? "Отлично!" : stars >= 1 ? "Хорошо!" : "Ничего, ещё раз!"}</div>
   <div class="qru">Правильно ${run.score} из ${tot} · ${pct}%</div><div style="font-size:34px;margin-top:8px">${starStr(stars)}</div>
   <div class="row"><button class="btn" id="again">Ещё раз</button><button class="btn ghost" data-go="${back}">Готово</button></div></div>`, "home");
  const id = run.exId; document.getElementById("again").onclick = () => id === "mistakes" ? mistakes(true) : id === "review" ? review(true) : startEx(id);
}

function mistakes(start) {
  const p = P(); const list = mistakesList(p);
  const items = list.map(([k, m]) => { const ex = exById(m.ex); return ex && ex.items[m.i] ? { it: ex.items[m.i], i: m.i, type: ex.type, exId: m.ex } : null; }).filter(Boolean);
  if (start && items.length) return startEx("mistakes", shuffle(items).slice(0, 15), "Мои ошибки");
  shell(`<div class="h">Мои ошибки 🎯</div><p class="sub">Здесь собираются задания с ошибками. Задание уходит, когда вы ответите правильно два раза подряд в разные дни или заходы.</p>
   ${items.length ? `<div class="card"><div class="emo">🎯</div><div class="q">${items.length} ${items.length === 1 ? "задание" : "заданий"}</div><div class="row"><button class="btn coral" id="go">Повторить</button></div></div>
   <div class="sec">ТЕМЫ</div>${[...new Set(items.map(x => exById(x.exId).topic))].map(t => `<div class="ex" style="min-height:56px"><span class="ic">📌</span><b>${esc(t)}</b></div>`).join("")}`
     : `<div class="empty">Ошибок пока нет. Отличная работа! 👏</div>`}`, "mistakes");
  const g = document.getElementById("go"); if (g) g.onclick = () => mistakes(true);
}

function reviewItems(p) {
  const now = Date.now(), out = [], seen = new Set();
  const add = (exId, i) => { const k = exId + "#" + i; if (seen.has(k)) return; const ex = exById(exId); if (!ex || !ex.items[i]) return; seen.add(k); out.push({ it: ex.items[i], i, type: ex.type, exId }); };
  Object.values(p.mistakes).filter(m => m.count > 0).sort((a, b) => b.count - a.count).forEach(m => add(m.ex, m.i));
  const topics = {};
  for (const x of p.log) { const t = topics[x.topic] || (topics[x.topic] = { n: 0, ok: 0 }); t.n++; t.ok += x.ok; }
  const weak = Object.entries(topics).filter(([, v]) => v.n >= 3 && v.ok / v.n < 0.8).sort((a, b) => a[1].ok / a[1].n - b[1].ok / b[1].n).map(([t]) => t);
  const items = p.items || {};
  for (const t of weak) for (const l of DATA.lessons) for (const ex of l.exercises) if (ex.topic === t)
    shuffle(ex.items.map((_, i) => i)).forEach(i => { const st = items[ex.id + "#" + i]; if (!st || st.streak < 2) add(ex.id, i); });
  Object.entries(items).filter(([, st]) => st.due && st.due <= now).sort((a, b) => a[1].due - b[1].due).forEach(([k]) => { const [e, i] = k.split("#"); add(e, +i); });
  return out.slice(0, 12);
}
function review(start) {
  const items = reviewItems(P());
  if (start && items.length) return startEx("review", shuffle(items), "Повторение дня");
  shell(`<div class="h">Повторение дня 🔁</div><p class="sub">Подборка из ваших ошибок и самых слабых тем. Каждый день новая.</p>
   ${items.length ? `<div class="card"><div class="emo">🔁</div><div class="q">${items.length} заданий</div><div class="row"><button class="btn coral" id="go">Начать</button></div></div>` : '<div class="empty">На сегодня повторять нечего. Проходите новые уроки! 🎉</div>'}`, "home");
  const g = document.getElementById("go"); if (g) g.onclick = () => review(true);
}

let dictLesson = "all", flash = null;
function dict(lid) {
  if (lid !== undefined) dictLesson = lid;
  const all = DATA.lessons.flatMap(l => l.words.map(w => Object.assign({ lesson: l.id }, w)));
  const words = dictLesson === "all" ? all : all.filter(w => w.lesson == dictLesson);
  shell(`<div class="h">Словарь 📚</div><p class="sub">Нажмите на слово, чтобы услышать. ${all.length} слов.</p>
   <div class="chips"><button class="chip ${dictLesson === "all" ? "on" : ""}" data-dl="all">Все</button>${DATA.lessons.map(l => `<button class="chip ${dictLesson == l.id ? "on" : ""}" data-dl="${l.id}">${esc(l.title)}</button>`).join("")}</div>
   <button class="btn coral" style="width:100%;margin-bottom:12px" id="cards">🃏 Учить карточками</button>
   <input class="search" id="q" placeholder="Поиск: слово по-русски или по-английски" autocomplete="off">
   <div id="wl" style="margin-top:12px"></div>`, "dict");
  const draw = () => { const q = document.getElementById("q").value.trim().toLowerCase();
    document.getElementById("wl").innerHTML = words.filter(w => !q || w.en.toLowerCase().includes(q) || w.ru.toLowerCase().includes(q)).map(w =>
      `<button class="word" data-say="${esc(w.en)}"><span class="e">${w.emoji}</span><span><b>${esc(w.en)}</b><span>[ ${esc(w.tr)} ]</span></span><span class="r">${esc(w.ru)} 🔊</span></button>`).join("") || '<div class="empty">Ничего не нашлось</div>'; };
  document.getElementById("q").oninput = draw; draw();
  document.getElementById("cards").onclick = () => { flash = { list: shuffle(words), i: 0, open: false }; cards(); };
}
function cards() {
  if (flash.i >= flash.list.length) { flash = null; toast("Все карточки пройдены! 👏"); return dict(); }
  const w = flash.list[flash.i];
  shell(`<button class="back" id="bk">← Словарь</button><div class="prog"><span class="bar"><i style="width:${flash.i / flash.list.length * 100}%"></i></span><b>${flash.i + 1} / ${flash.list.length}</b></div>
   <div class="card" id="fc" style="min-height:360px;display:flex;flex-direction:column;justify-content:center"><div class="emo">${w.emoji}</div>
   ${flash.open ? `<div class="q w">${esc(w.en)}</div><div class="qru">[ ${esc(w.tr)} ]</div><div class="q" style="font-size:26px">${esc(w.ru)}</div>` : `<div class="q" style="font-size:30px">${esc(w.ru)}</div><div class="qru">Вспомните по-английски и нажмите</div>`}</div>
   <div class="row">${flash.open ? `<button class="btn ghost" id="again">Ещё повторю</button><button class="btn" id="know">Знаю ✓</button>` : `<button class="btn coral" id="show">Показать</button>`}</div>`, "dict");
  document.getElementById("bk").onclick = () => { flash = null; dict(); };
  const show = () => { flash.open = true; cards(); play(w.en); };
  if (!flash.open) { document.getElementById("show").onclick = show; document.getElementById("fc").onclick = show; }
  else { document.getElementById("know").onclick = () => { flash.i++; flash.open = false; cards(); };
    document.getElementById("again").onclick = () => { flash.list.push(w); flash.i++; flash.open = false; cards(); }; }
}

function stats() {
  const p = P(), log = p.log;
  const ok = log.filter(x => x.ok).length, acc = log.length ? Math.round(ok / log.length * 100) : 0;
  const vids = Object.keys(p.videos).length, exs = Object.values(p.ex).filter(e => e.stars > 0).length;
  const topics = {};
  for (const x of log) { const t = topics[x.topic] || (topics[x.topic] = { n: 0, ok: 0 }); t.n++; t.ok += x.ok; }
  const rows = Object.entries(topics).sort((a, b) => a[1].ok / a[1].n - b[1].ok / b[1].n);
  const days = new Set(log.map(x => new Date(x.t).toDateString())).size;
  shell(`<div class="h">Мои успехи 📊</div><p class="sub">${PROFILES[me].name}: статистика на этом телефоне</p>
   <div class="kpis"><div class="kpi"><b>${vids}</b><span>видео</span></div><div class="kpi"><b>${exs}</b><span>упражнений</span></div><div class="kpi"><b>${acc}%</b><span>точность</span></div></div>
   <div class="kpis"><div class="kpi"><b>${log.length}</b><span>ответов</span></div><div class="kpi"><b>${days}</b><span>дней занятий</span></div><div class="kpi"><b>${mistakesList(p).length}</b><span>к повтору</span></div></div>
   <div class="kpis" style="grid-template-columns:repeat(2,minmax(0,1fr))"><div class="kpi"><b>${Object.values(p.items || {}).filter(x => x.streak >= 2).length}</b><span>заданий выучено</span></div><div class="kpi"><b>${Object.values(p.items || {}).filter(x => x.streak < 2).length}</b><span>в работе</span></div></div>
   <div class="stat"><h3>Темы: от слабых к сильным</h3>${rows.length ? rows.map(([t, v]) => { const pc = Math.round(v.ok / v.n * 100);
     return `<div class="trow"><span class="l">${esc(t)}</span><span class="bar"><i style="width:${pc}%;background:${pc < 60 ? "var(--v)" : pc < 85 ? "var(--sun)" : "var(--x)"}"></i></span><span class="p">${pc}%</span></div>`; }).join("") : '<div class="empty">Пока нет ответов. Начните с урока 0!</div>'}</div>
   <p class="sub" style="font-size:15px">Все ответы ${window.STATS_URL ? "отправляются Ярославу" : "сохраняются на телефоне"}, чтобы готовить уроки по вашим слабым местам.${ls.get("efp-queue", []).length && window.STATS_URL ? ` В очереди на отправку: ${ls.get("efp-queue", []).length}.` : ""}</p>`, "stats");
}

function profile() {
  shell(`<div class="h">Профиль</div><div class="card"><div class="emo">👋</div><div class="q">${PROFILES[me].name}</div><div class="row"><button class="btn" id="sw">Сменить человека</button></div><div class="row"><button class="btn ghost" id="rs">Начать заново</button></div><div class="fb" id="rsfb"></div></div>`, "home");
  let armed = false;
  document.getElementById("rs").onclick = () => {
    if (!armed) { armed = true; document.getElementById("rsfb").textContent = "Весь прогресс " + PROFILES[me].name + " на этом телефоне сотрётся. Нажмите ещё раз, чтобы подтвердить."; return; }
    ls.set("efp-" + me, null); try { localStorage.removeItem("efp-" + me); } catch (e) {} toast("Прогресс обнулён"); location.hash = "home"; route();
  };
  document.getElementById("sw").onclick = () => { ls.set("efp-profile", null); me = null; location.hash = ""; pick(); };
}

// ---------- routing ----------
function route() {
  if (!me) return pick();
  const h = location.hash.slice(1);
  if (!h || h === "home") return home();
  if (h.startsWith("lesson-")) return lesson(h.slice(7));
  if (h.startsWith("ex-")) return startEx(h.slice(3));
  if (h === "dict") return dict();
  if (h.startsWith("dict-")) return dict(h.slice(5));
  if (h === "mistakes") return mistakes();
  if (h === "review") return review();
  if (h === "stats") return stats();
  if (h === "profile") return profile();
  home();
}
window.addEventListener("hashchange", () => { if (!location.hash.startsWith("#ex-") || !run || run.exId !== location.hash.slice(4)) route(); });

document.addEventListener("click", e => {
  const t = e.target.closest("[data-me],[data-go],[data-video],[data-say],[data-ans],[data-p],[data-b],[data-dl],#clr,#chk");
  if (!t) return;
  if (t.dataset.me) { me = t.dataset.me; ls.set("efp-profile", me); location.hash = "home"; route(); return; }
  if (t.dataset.go) { const g = t.dataset.go; if (location.hash.slice(1) === g) route(); else location.hash = g; window.scrollTo(0, 0); return; }
  if (t.dataset.video) return video(t.dataset.video);
  if (t.dataset.dl) return dict(t.dataset.dl);
  if (t.dataset.say !== undefined) return play(t.dataset.say);
  if (!run) return;
  const cur = run.items[run.i]; if (!cur) return;
  if (t.dataset.ans !== undefined && !run.answered) {
    const ok = t.dataset.ans === cur.it.answer; t.classList.add(ok ? "good" : "bad");
    if (!ok) document.querySelectorAll(".opt").forEach(o => { if (o.dataset.ans === cur.it.answer) o.classList.add("good"); });
    return answer(ok, t.dataset.ans, cur.type === "listen" ? cur.it.say : (cur.it.say || cur.it.answer));
  }
  if (t.dataset.p !== undefined && !run.answered) { run.built.push(cur.it._t.find(x => x.k == t.dataset.p)); return showItem(); }
  if (t.dataset.b !== undefined && !run.answered) { run.built.splice(+t.dataset.b, 1); return showItem(); }
  if (t.id === "clr" && !run.answered) { run.built = []; return showItem(); }
  if (t.id === "chk" && !run.answered) { const given = run.built.map(x => x.w).join(" "); return answer(given === cur.it.answer, given, cur.it.answer + cur.it._q); }
});

try {
  if (window.RESET_TOKEN && localStorage.getItem("efp-reset") !== window.RESET_TOKEN) {
    Object.keys(localStorage).filter(k => k.startsWith("efp-")).forEach(k => localStorage.removeItem(k));
    localStorage.setItem("efp-reset", window.RESET_TOKEN);
  }
} catch (e) {}
fetch("data/lessons.json?v=" + Date.now()).then(r => r.json()).then(d => { DATA = d; me = ls.get("efp-profile", null); if (me && !PROFILES[me]) me = null; route(); flush(); })
  .catch(() => { app.innerHTML = '<div class="pick"><h1>Нет связи</h1><p>Не удалось загрузить уроки. Проверьте интернет и обновите страницу.</p></div>'; });
if ("serviceWorker" in navigator) navigator.serviceWorker.register("sw.js").catch(() => {});
}
