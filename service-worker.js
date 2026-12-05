const CACHE = "cap-ce1d-2027-v10-35-0";
const FILES = ["./", "./index.html", "./manifest.webmanifest", "./supabase-config.js", "./maya-avatar.jpg"];
self.addEventListener("install", event => {
  event.waitUntil(caches.open(CACHE).then(cache => cache.addAll(FILES)));
  self.skipWaiting();
});
self.addEventListener("activate", event => {
  event.waitUntil(caches.keys().then(keys => Promise.all(keys.filter(key => key !== CACHE).map(key => caches.delete(key)))));
  self.clients.claim();
});
self.addEventListener("fetch", event => {
  if (event.request.method !== "GET") return;
  const url = new URL(event.request.url);
  // Ne jamais mettre en cache les réponses Auth ou Data API de Supabase.
  // Une réponse API en cache pourrait afficher une progression périmée ou appartenant à un autre compte.
  if (url.hostname.endsWith(".supabase.co") || url.pathname.startsWith("/auth/") || url.pathname.startsWith("/rest/")) return;
  event.respondWith(caches.match(event.request).then(cached => cached || fetch(event.request).then(response => {
    if (response.ok && url.origin === self.location.origin) {
      const copy = response.clone();
      caches.open(CACHE).then(cache => cache.put(event.request, copy));
    }
    return response;
  }).catch(() => caches.match("./index.html"))));
});
