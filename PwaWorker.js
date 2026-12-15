/* Treazure Games PWA service worker.
   Makes the listing domain installable and opens the offer on push click. */
const CACHE = 'treazure-preland-v1';
const SHELL = ['./', 'index.html', 'pwa/', 'manifest.webmanifest',
  'icons/icon-192.png', 'icons/icon-512.png'];

self.addEventListener('install', (event) => {
  event.waitUntil(
    caches.open(CACHE).then((c) => c.addAll(SHELL)).then(() => self.skipWaiting())
  );
});

self.addEventListener('activate', (event) => {
  event.waitUntil(
    caches.keys()
      .then((keys) => Promise.all(keys.filter((k) => k !== CACHE).map((k) => caches.delete(k))))
      .then(() => self.clients.claim())
  );
});

self.addEventListener('fetch', (event) => {
  if (event.request.method !== 'GET') return;
  event.respondWith(
    fetch(event.request)
      .then((res) => {
        const copy = res.clone();
        caches.open(CACHE).then((c) => c.put(event.request, copy)).catch(() => {});
        return res;
      })
      .catch(() => caches.match(event.request).then((r) => r || caches.match('index.html')))
  );
});

/* Optional web push: payload JSON {title, body, url, icon} */
self.addEventListener('push', (event) => {
  let data = {};
  try { data = event.data ? event.data.json() : {}; } catch (e) { data = { body: event.data && event.data.text() }; }
  const title = data.title || 'Treazure Games';
  event.waitUntil(self.registration.showNotification(title, {
    body: data.body || 'Play Treazure Games online lottery.',
    icon: data.icon || 'icons/icon-192.png',
    badge: 'icons/icon-192.png',
    data: { url: data.url || 'pwa/?source=push' }
  }));
});

self.addEventListener('notificationclick', (event) => {
  event.notification.close();
  const url = (event.notification.data && event.notification.data.url) || 'pwa/?source=push';
  event.waitUntil(clients.openWindow(url));
});
