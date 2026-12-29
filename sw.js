/*!
 * 혜택레이더 (BenefitRadar) — Service Worker
 *
 * - 앱 껍데기(index.html, data.js, manifest.json, 아이콘, privacy.html)를 미리 캐시합니다.
 * - data.js 등 목록을 수정하고 배포할 때는 아래 CACHE_VERSION을 꼭 올려 주세요.
 *   (예: 'benefitradar-v1.0.0' → 'benefitradar-v1.0.1')
 */
var CACHE_VERSION = 'benefitradar-v1.0.0';

var APP_SHELL = [
  './',
  './index.html',
  './data.js',
  './manifest.json',
  './privacy.html',
  './icons/favicon-32.png',
  './icons/favicon-64.png',
  './icons/icon-180.png',
  './icons/icon-192.png',
  './icons/icon-512.png',
  './icons/icon-maskable-512.png'
];

self.addEventListener('install', function (event) {
  event.waitUntil(
    caches.open(CACHE_VERSION).then(function (cache) {
      return cache.addAll(APP_SHELL);
    }).then(function () {
      return self.skipWaiting();
    })
  );
});

self.addEventListener('activate', function (event) {
  event.waitUntil(
    caches.keys().then(function (keys) {
      return Promise.all(keys.map(function (key) {
        if (key !== CACHE_VERSION && key.indexOf('benefitradar-') === 0) {
          return caches.delete(key);
        }
        return null;
      }));
    }).then(function () {
      return self.clients.claim();
    })
  );
});

self.addEventListener('fetch', function (event) {
  var req = event.request;
  if (req.method !== 'GET') return;

  var url;
  try { url = new URL(req.url); } catch (e) { return; }
  // 외부 링크(캘린더 추가, 공식 페이지 등)는 서비스 워커가 가로채지 않습니다.
  if (url.origin !== self.location.origin) return;

  // 페이지 이동: 네트워크 우선 → 실패하면 캐시된 index.html (오프라인 지원)
  if (req.mode === 'navigate') {
    event.respondWith(
      fetch(req).then(function (res) {
        if (res && res.status === 200) {
          var copy = res.clone();
          caches.open(CACHE_VERSION).then(function (cache) {
            cache.put(new Request('./index.html'), copy);
          });
        }
        return res;
      }).catch(function () {
        return caches.match('./index.html').then(function (hit) {
          return hit || caches.match('./');
        });
      })
    );
    return;
  }

  // 정적 파일: 캐시 먼저 보여주고, 백그라운드에서 최신 파일로 갱신 (stale-while-revalidate)
  event.respondWith(
    caches.match(req).then(function (cached) {
      var network = fetch(req).then(function (res) {
        if (res && res.status === 200 && res.type === 'basic') {
          var copy = res.clone();
          caches.open(CACHE_VERSION).then(function (cache) {
            cache.put(req, copy);
          });
        }
        return res;
      }).catch(function () {
        return cached;
      });
      return cached || network;
    })
  );
});
