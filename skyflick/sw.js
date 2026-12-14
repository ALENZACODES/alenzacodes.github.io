// SKYFLICK moved to /ghostrise/. This worker replaces the old offline worker at /skyflick/,
// clears its caches, removes itself and sends open pages to the same address under /ghostrise/.
self.addEventListener('install', () => self.skipWaiting());
self.addEventListener('activate', event => event.waitUntil((async () => {
  const keys = await caches.keys();
  await Promise.all(keys.filter(key => key.startsWith('skyflick-')).map(key => caches.delete(key)));
  await self.registration.unregister();
  const windows = await self.clients.matchAll({ type: 'window' });
  for (const client of windows) {
    try {
      const url = new URL(client.url);
      client.navigate('/ghostrise/' + url.pathname.replace(/^\/skyflick\/?/, '') + url.search + url.hash);
    } catch (e) { /* the page can still be reloaded by hand */ }
  }
})()));
