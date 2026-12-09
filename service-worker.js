const CACHE = "cap-ce1d-2027-v16-72-0";
const FILES = ["./", "./index.html", "./manifest.webmanifest", "./supabase-config.js", "./maya-avatar.jpg", "./atelier-constructions-mesures.html", "./atelier-constructions-geometrie.html", "./atelier-raisonnement-geometrie.html", "./atelier-solides-espace.html", "./atelier-fractions-nombres-rationnels.html", "./atelier-nombres-calculs.html", "./atelier-algebre-mise-en-equation.html", "./atelier-statistiques-donnees.html", "./atelier-grandeurs-mesures.html", "./atelier-probabilites.html"];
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
  event.respondWith(caches.match(event.request).then(cached => cached || fetch(event.request)));
});
