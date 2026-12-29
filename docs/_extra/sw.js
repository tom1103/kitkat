/* Documentation Danfoss hors ligne.
   Les gammes enregistrees depuis la page « Consultation hors ligne » sont dans des caches
   « rtd-<gamme>@<version> ». En ligne, le reseau reste prioritaire (contenu a jour) ;
   sans reseau, ou s'il ne repond pas, la page enregistree est servie. */
const SCOPE = new URL('./', self.location).href;
const TIMEOUT = 5000;

self.addEventListener('install', () => self.skipWaiting());
self.addEventListener('activate', e => e.waitUntil(self.clients.claim()));

function key(url) {
  const u = new URL(url);
  u.search = ''; u.hash = '';
  if (u.pathname.endsWith('/')) u.pathname += 'index.html';
  return u.href;
}

async function saved(k) {
  for (const name of await caches.keys()) {
    if (!name.startsWith('rtd-')) continue;
    const r = await (await caches.open(name)).match(k);
    if (r) return r;
  }
}

function missing() {
  return new Response(
    '<!DOCTYPE html><html lang="fr"><meta charset="utf-8">' +
    '<meta name="viewport" content="width=device-width,initial-scale=1">' +
    '<title>Page non enregistrée</title>' +
    '<body style="font-family:sans-serif;max-width:36em;margin:4em auto;padding:0 1em">' +
    '<h1>Page non enregistrée</h1><p>Vous êtes hors ligne et cette documentation n\'a pas été ' +
    'enregistrée sur cet appareil.</p><p><a href="' + SCOPE + 'hors-ligne.html">Voir les gammes ' +
    'enregistrées</a> · <a href="javascript:history.back()">Revenir</a></p>',
    { status: 503, headers: { 'Content-Type': 'text/html; charset=utf-8' } });
}

async function answer(req) {
  const k = key(req.url);
  if (k.includes('/_images/')) {
    const r = await saved(k);
    if (r) return r;
  }
  const net = fetch(req);
  net.catch(() => {});
  try {
    const first = await Promise.race([net, new Promise(ok => setTimeout(ok, TIMEOUT))]);
    if (first) return first;
    return (await saved(k)) || await net;   // reseau trop lent
  } catch (err) {
    return (await saved(k)) || (req.mode === 'navigate' ? missing() : Response.error());
  }
}

self.addEventListener('fetch', e => {
  if (e.request.method === 'GET' && e.request.url.startsWith(SCOPE)) e.respondWith(answer(e.request));
});
