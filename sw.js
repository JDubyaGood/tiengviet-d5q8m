// Minimal service worker: lets the app be installed on a phone. Network first, so new lessons always show up.
self.addEventListener('install',e=>self.skipWaiting());
self.addEventListener('activate',e=>e.waitUntil(self.clients.claim()));
self.addEventListener('fetch',e=>{});
