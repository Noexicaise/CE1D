const CACHE = "cap-ce1d-2027-v17-74-0";
const FILES = ["./", "./index.html", "./supports-visuels-officiels.html", "./assets/official/language-supports/manifest.json", "./assets/official/language-supports/fr/2022_lecture_p27.webp", "./assets/official/language-supports/fr/2022_lecture_p33.webp", "./assets/official/language-supports/fr/2022_lecture_p34.webp", "./assets/official/language-supports/fr/2023_lecture_p18.webp", "./assets/official/language-supports/fr/2024_lecture_p29.webp", "./assets/official/language-supports/fr/2024_lecture_p30.webp", "./assets/official/language-supports/fr/2024_lecture_p31.webp", "./assets/official/language-supports/fr/2024_lecture_p32.webp", "./assets/official/language-supports/fr/2025_lecture_p43.webp", "./assets/official/language-supports/fr/2025_lecture_p44.webp", "./assets/official/language-supports/fr/2025_lecture_p45.webp", "./assets/official/language-supports/fr/2025_lecture_p46.webp", "./assets/official/language-supports/fr/2025_lecture_p47.webp", "./assets/official/language-supports/fr/2025_lecture_p48.webp", "./assets/official/language-supports/fr/2025_lecture_p49.webp", "./assets/official/language-supports/fr/2025_lecture_p50.webp", "./assets/official/language-supports/fr/2026_lecture_p38.webp", "./assets/official/language-supports/fr/2026_lecture_p40.webp", "./assets/official/language-supports/fr/2026_lecture_p42.webp", "./assets/official/language-supports/fr/2026_lecture_p44.webp", "./assets/official/language-supports/fr/2026_lecture_p45.webp", "./assets/official/language-supports/fr/2026_lecture_p46.webp", "./assets/official/language-supports/fr/2026_lecture_p47.webp", "./assets/official/language-supports/nl/2025_lecture_p08.webp", "./assets/official/language-supports/nl/2025_lecture_p09.webp", "./assets/official/language-supports/nl/2025_lecture_p10.webp", "./assets/official/language-supports/nl/2025_lecture_p11.webp", "./assets/official/language-supports/nl/2025_lecture_p14.webp", "./assets/official/language-supports/nl/2025_lecture_p20.webp", "./assets/official/language-supports/nl/2025_lecture_p21.webp", "./assets/official/language-supports/nl/2025_lecture_p22.webp", "./assets/official/language-supports/nl/2025_oral_p03.webp", "./assets/official/language-supports/nl/2025_oral_p04.webp", "./assets/official/language-supports/nl/2025_oral_p05.webp", "./assets/official/language-supports/nl/2025_oral_p06.webp", "./assets/official/language-supports/nl/2025_oral_p07.webp", "./assets/official/language-supports/nl/2025_oral_p08.webp", "./assets/official/language-supports/nl/2025_oral_p09.webp", "./assets/official/language-supports/nl/2025_oral_p10.webp", "./assets/official/language-supports/nl/2025_oral_p25.webp", "./assets/official/language-supports/nl/2025_oral_p26.webp", "./assets/official/language-supports/nl/2025_oral_p27.webp", "./assets/official/language-supports/nl/2025_oral_p28.webp", "./assets/official/language-supports/nl/2025_oral_p29.webp", "./assets/official/language-supports/nl/2025_oral_p30.webp", "./assets/official/language-supports/nl/2025_oral_p31.webp", "./assets/official/language-supports/nl/2025_oral_p32.webp", "./assets/official/language-supports/nl/2025_oral_p47.webp", "./assets/official/language-supports/nl/2025_oral_p48.webp", "./assets/official/language-supports/nl/2025_oral_p49.webp", "./assets/official/language-supports/nl/2025_oral_p50.webp", "./assets/official/language-supports/nl/2025_oral_p51.webp", "./assets/official/language-supports/nl/2025_oral_p52.webp", "./assets/official/language-supports/nl/2025_oral_p53.webp", "./assets/official/language-supports/nl/2025_oral_p54.webp", "./assets/official/language-supports/nl/2026_lecture_p07.webp", "./assets/official/language-supports/nl/2026_lecture_p08.webp", "./assets/official/language-supports/nl/2026_lecture_p12.webp", "./assets/official/language-supports/nl/2026_lecture_p13.webp", "./fiches-visuelles-sciences.html", "./atelier-pratique-sciences.html", "./laboratoire-interactif-sciences.html", "./fiabilite-mesures-sciences.html", "./lire-graphiques-sciences.html", "./analyse-croisee-sciences.html", "./analyse-mesures-atypiques-sciences.html", "./variables-controlees-sciences.html", "./schemas-manipulables-sciences.html", "./atelier-construction-sciences.html", "./simulation-orale-neerlandais.html", "./atelier-problemes-experimentaux-sciences.html", "./manifest.webmanifest", "./assets/audio/nl-listening-30.mp3", "./assets/audio/nl-listening-31.mp3", "./assets/audio/nl-listening-32.mp3","./assets/audio/nl-listening-33.mp3","./assets/audio/nl-listening-34.mp3","./assets/audio/nl-listening-35.mp3","./assets/audio/nl-listening-36.mp3","./assets/audio/nl-listening-37.mp3","./assets/audio/nl-listening-38.mp3","./assets/audio/nl-listening-39.mp3","./assets/audio/nl-listening-40.mp3","./assets/audio/nl-listening-41.mp3","./assets/audio/nl-listening-42.mp3","./assets/audio/nl-listening-43.mp3","./assets/audio/nl-listening-44.mp3","./assets/audio/nl-listening-47.mp3", "./assets/audio/nl-listening-48.mp3", "./assets/audio/nl-listening-49.mp3", "./assets/audio/nl-listening-50.mp3", "./assets/audio/nl-listening-51.mp3", "./assets/audio/nl-listening-52.mp3", "./assets/audio/nl-listening-53.mp3", "./assets/audio/nl-listening-54.mp3", "./assets/audio/nl-listening-55.mp3", "./assets/audio/nl-listening-56.mp3", "./assets/audio/nl-listening-57.mp3", "./assets/audio/nl-listening-58.mp3", "./assets/audio/nl-listening-59.mp3", "./assets/audio/nl-listening-60.mp3", "./assets/audio/nl-listening-61.mp3", "./assets/audio/nl-listening-62.mp3", "./assets/audio/fr-listening-09.mp3", "./assets/audio/fr-listening-10.mp3", "./assets/audio/fr-listening-11.mp3", "./assets/audio/fr-listening-12.mp3","./assets/audio/nl-listening-46.mp3","./assets/audio/nl-listening-45.mp3", "./supabase-config.js", "./maya-avatar.jpg", "./atelier-constructions-mesures.html", "./atelier-constructions-geometrie.html", "./atelier-raisonnement-geometrie.html", "./atelier-solides-espace.html", "./atelier-fractions-nombres-rationnels.html", "./atelier-nombres-calculs.html", "./atelier-algebre-mise-en-equation.html", "./atelier-statistiques-donnees.html", "./atelier-grandeurs-mesures.html", "./atelier-probabilites.html", "./assets/audio/fr-listening-01.mp3", "./assets/audio/fr-listening-02.mp3", "./assets/audio/fr-listening-03.mp3", "./assets/audio/fr-listening-04.mp3", "./assets/audio/fr-listening-05.mp3", "./assets/audio/fr-listening-06.mp3", "./assets/audio/fr-listening-07.mp3", "./assets/audio/fr-listening-08.mp3", "./assets/audio/nl-listening-01.mp3", "./assets/audio/nl-listening-02.mp3", "./assets/audio/nl-listening-03.mp3", "./assets/audio/nl-listening-04.mp3", "./assets/audio/nl-listening-05.mp3", "./assets/audio/nl-listening-06.mp3", "./assets/audio/nl-listening-07.mp3", "./assets/audio/nl-listening-08.mp3", "./assets/audio/nl-listening-09.mp3", "./assets/audio/nl-listening-10.mp3", "./assets/audio/nl-listening-11.mp3", "./assets/audio/nl-listening-12.mp3", "./assets/audio/nl-listening-13.mp3", "./assets/audio/nl-listening-14.mp3", "./assets/audio/nl-listening-15.mp3", "./assets/audio/nl-listening-16.mp3", "./assets/audio/nl-listening-17.mp3", "./assets/audio/nl-listening-18.mp3", "./assets/audio/nl-listening-19.mp3", "./assets/audio/nl-listening-20.mp3", "./assets/audio/nl-listening-21.mp3", "./assets/audio/nl-listening-22.mp3", "./assets/audio/nl-listening-23.mp3", "./assets/audio/nl-listening-24.mp3", "./assets/audio/nl-listening-25.mp3", "./assets/audio/nl-listening-26.mp3", "./assets/audio/nl-listening-27.mp3", "./assets/audio/nl-listening-28.mp3", "./assets/audio/nl-listening-29.mp3"];

self.addEventListener("install", event => {
  event.waitUntil((async () => {
    const cache = await caches.open(CACHE);
    try { await cache.addAll(FILES); } catch (error) { console.warn("Pré-cache partiel : le réseau reste prioritaire", error); }
    await self.skipWaiting();
  })());
});

self.addEventListener("activate", event => {
  event.waitUntil((async () => {
    const keys = await caches.keys();
    await Promise.all(keys.filter(key => key.startsWith("cap-ce1d-2027-") && key !== CACHE).map(key => caches.delete(key)));
    await self.clients.claim();
  })());
});

self.addEventListener("fetch", event => {
  const request = event.request;
  if (request.method !== "GET") return;
  const url = new URL(request.url);
  if (url.origin !== self.location.origin || url.pathname.endsWith("/service-worker.js")) return;

  // Network-first: the deployed HTML, questions, audio and assets take precedence.
  // The cache is used only when the network is unavailable.
  event.respondWith((async () => {
    const cache = await caches.open(CACHE);
    try {
      const response = await fetch(request, { cache: "no-store" });
      if (response && response.status === 200 && response.type === "basic") {
        await cache.put(request, response.clone());
      }
      return response;
    } catch (error) {
      const cached = await caches.match(request);
      if (cached) return cached;
      if (request.mode === "navigate") {
        const fallback = await caches.match("./index.html");
        if (fallback) return fallback;
      }
      throw error;
    }
  })());
});
