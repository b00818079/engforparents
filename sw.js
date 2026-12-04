const CACHE = "efp-v6";
const SHELL = ["./", "index.html", "style.css", "app.js", "config.js", "manifest.webmanifest", "icons/icon-192.png",
  "fonts/nunito-cyrillic-700-normal.woff2", "fonts/nunito-cyrillic-800-normal.woff2", "fonts/nunito-cyrillic-900-normal.woff2",
  "fonts/nunito-latin-700-normal.woff2", "fonts/nunito-latin-800-normal.woff2", "fonts/nunito-latin-900-normal.woff2"];
self.addEventListener("install", e => { e.waitUntil(caches.open(CACHE).then(c => c.addAll(SHELL)).then(() => self.skipWaiting())); });
self.addEventListener("activate", e => { e.waitUntil(caches.keys().then(ks => Promise.all(ks.filter(k => k !== CACHE).map(k => caches.delete(k)))).then(() => self.clients.claim())); });
self.addEventListener("fetch", e => {
  const u = new URL(e.request.url);
  if (e.request.method !== "GET" || u.origin !== location.origin || u.pathname.endsWith(".mp4")) return;
  const isAsset = /\.(mp3|jpg|png|woff2)$/.test(u.pathname);
  if (isAsset) {  // cache first
    e.respondWith(caches.match(e.request).then(r => r || fetch(e.request).then(res => { const c = res.clone(); caches.open(CACHE).then(ca => ca.put(e.request, c)); return res; })));
  } else {        // network first, fall back to cache
    e.respondWith(fetch(e.request).then(res => { const c = res.clone(); caches.open(CACHE).then(ca => ca.put(u.pathname.endsWith(".json") ? new Request(u.pathname) : e.request, c)); return res; })
      .catch(() => caches.match(u.pathname.endsWith(".json") ? new Request(u.pathname) : e.request, { ignoreSearch: true })));
  }
});
