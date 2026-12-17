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
 *
 * The reference sequence is not on this site: GW streams it from igv.org in fixed 256 KiB
 * pages. "Fetch bundle" stores the pages under every prepared view, and this worker also
 * keeps the pages a student fetches while exploring (up to VISITED_MAX), so both are
 * answered from disk next time. Any other part of the genome goes to igv.org as before.
 */
const CACHE = "met995-bundle-v1";
const CACHED_PATHS = /\/(bundle|gw)\//;
// Keep in step with index.html, which pre-fetches reference pages under the same keys
const REFERENCE = /^https:\/\/igv\.org\/genomes\/data\/hg38\/hg38\.fa(\.fai)?$/;
const REF_PAGE = 256 * 1024;
const VISITED = "met995-ref-visited-v1";
const VISITED_MAX = 400;  // pages kept from exploring: about 100 MB

self.addEventListener("install", () => self.skipWaiting());
self.addEventListener("activate", (event) => event.waitUntil(self.clients.claim()));

self.addEventListener("fetch", (event) => {
  const request = event.request;
  if (request.method !== "GET" && request.method !== "HEAD") return;
  const url = new URL(request.url);
  // index.html pre-fetches with a query string, which is left alone here
  if (request.method === "GET" && !url.search && REFERENCE.test(url.origin + url.pathname)) { event.respondWith(reference(event, request, url)); return; }
  if (url.origin !== self.location.origin || !CACHED_PATHS.test(url.pathname)) return;
  // views.json is small and changes between lectures: fetch it fresh when online
  event.respondWith(/\/gw\/|\/bundle\/views\.json$/.test(url.pathname) ? networkFirst(request, url) : fromCache(request, url));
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

// A stored reference page is keyed by the byte offset it starts at and carries the size of
// the whole remote file, so any range inside it can be answered as a server would.
const pageKey = (url, start) => url.origin + url.pathname + "?met995=" + start;

async function reference(event, request, url) {
  const m = /^bytes=(\d+)-(\d+)$/.exec((request.headers.get("Range") || "").trim());
  if (!m) return fetch(request);
  const start = Number(m[1]), end = Number(m[2]), base = Math.floor(start / REF_PAGE) * REF_PAGE;
  const key = pageKey(url, base);
  try {
    const hit = (await (await caches.open(CACHE)).match(key)) || (await (await caches.open(VISITED)).match(key));
    if (hit) {
      const total = Number(hit.headers.get("X-Total")), blob = await hit.blob();
      const last = Math.min(end, total - 1);
      if (total > 0 && last >= start && last - base < blob.size) {
        return new Response(blob.slice(start - base, last - base + 1), {
          status: 206,
          headers: {
            "Accept-Ranges": "bytes", "Content-Type": "application/octet-stream", "X-MET995-Cache": "hit",
            "Content-Length": String(last - start + 1), "Content-Range": `bytes ${start}-${last}/${total}`,
          },
        });
      }
    }
  } catch (ignore) {}
  const response = await fetch(request);
  // Keep whole pages fetched while exploring; anything else (probes, odd ranges) passes through
  const range = /^bytes (\d+)-(\d+)\/(\d+)$/.exec(response.headers.get("Content-Range") || "");
  if (response.status === 206 && range && start === base) {
    const last = Number(range[2]), total = Number(range[3]);
    if (Number(range[1]) === start && last === Math.min(base + REF_PAGE, total) - 1) {
      const copy = response.clone();
      event.waitUntil((async () => {
        try {
          const cache = await caches.open(VISITED);
          await cache.put(key, new Response(await copy.blob(), { headers: { "X-Total": String(total) } }));
          const keys = await cache.keys();
          for (const old of keys.slice(0, Math.max(0, keys.length - VISITED_MAX))) await cache.delete(old);
        } catch (ignore) {}
      })());
    }
  }
  return response;
}
