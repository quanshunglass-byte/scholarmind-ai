/* ScholarMind AI — PWA service worker (v2.1). Cache static assets, never cache API POSTs. */
const CACHE = 'scholarmind-v2-1';
const ASSETS = ['/', '/manifest.webmanifest', '/assets/scholarmind-icon.png', '/assets/scholarmind-logo.png', '/assets/icon-192.png', '/assets/icon-512.png', '/favicon.ico'];
self.addEventListener('install', e => { e.waitUntil(caches.open(CACHE).then(c => c.addAll(ASSETS)).catch(()=>{})); self.skipWaiting(); });
self.addEventListener('activate', e => { e.waitUntil(caches.keys().then(keys => Promise.all(keys.filter(k => k !== CACHE).map(k => caches.delete(k))))); self.clients.claim(); });
self.addEventListener('fetch', e => {
  const url = new URL(e.request.url);
  if (e.request.method !== 'GET' || url.origin !== self.location.origin) return;
  if (['/grade','/extract','/papers','/ai','/library','/stats','/export','/login','/logout','/healthz'].includes(url.pathname)) return;
  e.respondWith(fetch(e.request).then(res => {
    const copy = res.clone();
    caches.open(CACHE).then(c => c.put(e.request, copy)).catch(()=>{});
    return res;
  }).catch(() => caches.match(e.request).then(r => r || caches.match('/'))));
});
