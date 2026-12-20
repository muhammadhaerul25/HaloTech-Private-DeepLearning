const CACHE_NAME = 'halotech-pwa-v35';
const PRECACHE_ASSETS = [
  './',
  './index.html',
  './courses.json',
  './manifest.webmanifest',
  './assets/icon-192.png',
  './assets/icon-512.png',
  './courses/deep-learning/sessions.json',
  './courses/deep-learning/materials/P01/P01_understanding_images_processing_eda.html',
  './courses/deep-learning/materials/P02/p02_teori_neural_network.html',
  './courses/deep-learning/materials/P03/P03_data_preparation_pipeline.html',
  './courses/deep-learning/materials/P04/P04_cnn_architectures_transfer_learning.html',
  './courses/deep-learning/materials/P05/P05_model_selection_training_evaluation.html',
  './courses/deep-learning/materials/P06 Half-Project/half-guideline-project.html',
  './courses/deep-learning/materials/P07 Half-Project 2/half-guideline-project-2.html',
  './courses/deep-learning/materials/P08 Half-Project 3/half-guideline-project-3.html',
  './courses/website-portfolio-ai/sessions.json',
  './courses/website-portfolio-ai/materials/P01/P01_building_website_portfolio_with_ai.html'
];

self.addEventListener('install', (event) => {
  event.waitUntil(
    caches.open(CACHE_NAME)
      .then((cache) => cache.addAll(PRECACHE_ASSETS))
      .then(() => self.skipWaiting())
  );
});

self.addEventListener('activate', (event) => {
  event.waitUntil(
    caches.keys()
      .then((keys) => Promise.all(keys.filter((k) => k !== CACHE_NAME).map((k) => caches.delete(k))))
      .then(() => self.clients.claim())
  );
});

self.addEventListener('fetch', (event) => {
  if (event.request.method !== 'GET') return;

  const url = new URL(event.request.url);
  const isDynamic = url.pathname.endsWith('.html') ||
                    url.pathname.endsWith('.json') ||
                    url.pathname === '/' ||
                    url.pathname === '/portfolio-ai' ||
                    /^\/(?:[a-z0-9-]+\/)?p0?[1-9]\d?b?$/i.test(url.pathname);

  if (isDynamic) {
    event.respondWith(
      fetch(event.request)
        .then((resp) => {
          if (resp && resp.status === 200 && resp.type === 'basic') {
            const copy = resp.clone();
            caches.open(CACHE_NAME).then((cache) => cache.put(event.request, copy));
          }
          return resp;
        })
        .catch(() => caches.match(event.request))
    );
    return;
  }

  event.respondWith(
    caches.match(event.request).then((cached) => {
      const fetched = fetch(event.request)
        .then((resp) => {
          if (resp && resp.status === 200 && resp.type === 'basic') {
            const copy = resp.clone();
            caches.open(CACHE_NAME).then((cache) => cache.put(event.request, copy));
          }
          return resp;
        })
        .catch(() => cached);
      return cached || fetched;
    })
  );
});
