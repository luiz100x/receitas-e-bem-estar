const C='clubpan-v4';
self.addEventListener('install',e=>{self.skipWaiting();e.waitUntil(caches.open(C).then(c=>c.addAll(['./','index.html','data.js','manifest.json','icon.png'])))});
self.addEventListener('activate',e=>e.waitUntil(caches.keys().then(ks=>Promise.all(ks.filter(k=>k!==C).map(k=>caches.delete(k)))).then(()=>self.clients.claim())));
self.addEventListener('fetch',e=>{const r=e.request;
  // video (pedidos por partes) y lo que no es GET van directo a la red
  if(r.method!=='GET'||r.headers.has('range')||/\.mp4(\?|$)/.test(r.url))return;
  e.respondWith(fetch(r).then(x=>{if(x.ok&&x.status===200&&(x.type==='basic'||x.type==='cors')){const k=x.clone();caches.open(C).then(c=>c.put(r,k))}return x}).catch(()=>caches.match(r,{ignoreSearch:r.mode==='navigate'}).then(m=>m||(r.mode==='navigate'?caches.match('./'):Response.error()))))});
