/* MET995 service worker: answers requests for the teaching bundle from the browser cache.
 *
 * index.html's "Fetch bundle" button stores every file in bundle/manifest.json in the
 * Cache Storage bucket below. GW and igv.js read genomic files with HTTP Range requests,
 * so this worker cuts the requested byte range out of the cached file and replies 206,
 * as a web server would. Anything not cached goes to the network unchanged, so the
 * decks work the same without the bundle, only slower and online-only.
 *
 * The GW viewer itself (gw/) is the exception: it is asked from the network first and the
 * cached copy is only the offline fallback, so a newly published GW build is picked up
 * on the next page load without anyone having to fetch the bundle again.
 */
const CACHE = "met995-bundle-v1";
const CACHED_PATHS = /\/(bundle|gw)\//;

self.addEventListener("install", () => self.skipWaiting());
self.addEventListener("activate", (event) => event.waitUntil(self.clients.claim()));

self.addEventListener("fetch", (event) => {
  const request = event.request;
  if (request.method !== "GET" && request.method !== "HEAD") return;
  const url = new URL(request.url);
  if (url.origin !== self.location.origin || !CACHED_PATHS.test(url.pathname)) return;
  event.respondWith(/\/gw\//.test(url.pathname) ? networkFirst(request, url) : fromCache(request, url));
});

async function networkFirst(request, url) {
  try {
    const fresh = await fetch(request, { cache: "no-cache" });
    if (fresh.ok || fresh.status === 206 || fresh.status === 304) return fresh;
  } catch (offline) {}
  return fromCache(request, url);
}

async function fromCache(request, url) {
  let hit;
  try { hit = await (await caches.open(CACHE)).match(url.origin + url.pathname); } catch (ignore) {}
  if (!hit) return fetch(request);
  const blob = await hit.blob();
  const size = blob.size;
  const headers = {
    "Accept-Ranges": "bytes",
    "Content-Type": hit.headers.get("Content-Type") || "application/octet-stream",
    "X-MET995-Cache": "hit",
  };
  if (request.method === "HEAD") return new Response(null, { status: 200, headers: { ...headers, "Content-Length": String(size) } });
  const range = request.headers.get("Range");
  if (!range) return new Response(blob, { status: 200, headers: { ...headers, "Content-Length": String(size) } });
  const m = /^bytes=(\d*)-(\d*)$/.exec(range.trim());
  let start, end;
  if (m && m[1] !== "") { start = Number(m[1]); end = m[2] === "" ? size - 1 : Math.min(Number(m[2]), size - 1); }
  else if (m && m[2] !== "") { start = Math.max(0, size - Number(m[2])); end = size - 1; }
  if (!m || start === undefined || start >= size || start > end) {
    return new Response(null, { status: 416, headers: { "Content-Range": `bytes */${size}` } });
  }
  return new Response(blob.slice(start, end + 1), {
    status: 206,
    headers: { ...headers, "Content-Length": String(end - start + 1), "Content-Range": `bytes ${start}-${end}/${size}` },
  });
}
