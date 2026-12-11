// Scope-relative paths: works at a GitHub repository URL or a custom domain.
const PREFIX = 'sushilike-web-' + self.registration.scope + '-';
const CACHE = PREFIX + 'v2-5ee4770a8d';
const FILES = [
  "./",
  "./index.html",
  "./style.css",
  "./font.css",
  "./app.js",
  "./config.js",
  "./menu.js",
  "./pwa.js",
  "./manifest.webmanifest",
  "./img/avo.webp",
  "./img/cream.webp",
  "./img/crispy.webp",
  "./img/futo.webp",
  "./img/gohan.webp",
  "./img/hoso.webp",
  "./img/icon-180.png",
  "./img/icon-192.png",
  "./img/icon-512.png",
  "./img/icon-maskable.png",
  "./img/logo.png",
  "./img/nigiri.webp",
  "./img/panko.webp",
  "./img/sake.webp",
  "./img/sashimi.webp",
  "./img/sin.webp",
  "./img/snack.webp",
  "./img/special.webp",
  "./img/ura.webp"
];
self.addEventListener('install', event => {
  event.waitUntil((async () => {
    const cache=await caches.open(CACHE);
    await cache.addAll(FILES.map(url=>new Request(new URL(url,self.registration.scope),{cache:'reload'})));
    await self.skipWaiting();
  })());
});
self.addEventListener('activate', event => {
  event.waitUntil((async()=>{
    for(const key of await caches.keys()) if(key.startsWith(PREFIX)&&key!==CACHE) await caches.delete(key);
    await self.clients.claim();
  })());
});
self.addEventListener('fetch', event => {
  const req=event.request; const url=new URL(req.url);
  if(req.method!=='GET'||url.origin!==self.location.origin||!url.href.startsWith(self.registration.scope))return;
  // Use fresh menu, configuration and interface online; retain the last successful copy for offline browsing.
  event.respondWith((async()=>{
    const cache=await caches.open(CACHE);
    try {
      const response=await fetch(req,{cache:'no-cache'});
      if(response.ok){await cache.put(req,response.clone());return response;}
      if(response.status!==404&&response.status<500)return response;
      const previous=await cache.match(req);if(previous)return previous;
      if(req.mode==='navigate'){const page=await cache.match(new URL('./index.html',self.registration.scope));if(page)return page;}
      return response;
    } catch (err) {
      const saved=await cache.match(req);if(saved)return saved;
      if(req.mode==='navigate'){const page=await cache.match(new URL('./index.html',self.registration.scope));if(page)return page;}
      return new Response('Sin conexión',{status:503,headers:{'Content-Type':'text/plain; charset=utf-8'}});
    }
  })());
});
