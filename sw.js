// 학습지 모음 앱의 서비스 워커
// - 목록 화면과 화면용 학습지는 미리 저장해 두어 인터넷이 끊겨도 열려요.
// - PDF는 한 번 연 것만 저장해 둬요 (모두 미리 받으면 용량이 커서).
// 학습지를 추가하거나 고치면 VERSION 숫자를 하나 올려요.
const VERSION = 20;
const PREFIX = 'study-';
const CACHE = `${PREFIX}v${VERSION}`;
const FILES = [
  './', 'index.html', 'manifest.json',
  'icons/icon-192.png', 'icons/icon-512.png', 'icons/icon-180.png', 'icons/icon-maskable-512.png',
  'math/screen/5-1_자연수의혼합계산_연산기호넣기_검산계단.html',
  'math/screen/5-1_2단원_약수와배수_짝꿍문제.html',
  'math/screen/5-1_2단원_약수와배수_짝꿍문제_거꾸로빈칸.html',
  'math/screen/5-1_3단원_규칙과대응_짝꿍문제.html',
  'math/screen/5-2_1단원_수의범위_거꾸로문제_출발선연습.html',
  'math/screen/5-2_2단원_분수의곱셈_짝꿍문제.html',
  'math/screen/5-2_3단원_합동과대칭_짝꿍문제_대응변찾기.html',
  'math/screen/5-2_5단원_직육면체_근거쓰기.html',
  'math/screen/수학_학습관리표.html',
  'english/screen/리드온150_주간학습지_꿀벌의춤.html',
  'english/screen/리드온150_단어연습_유닛1-8.html',
  'english/screen/리드온150-3권_유닛1_MollogsRiddle.html',
  'english/screen/리드온150-3권_유닛2_MandelasFight.html',
  'english/screen/리드온150-3권_유닛3_TheSaddestStory.html',
  'english/screen/리드온150-3권_유닛4_BeethovensOde.html',
  'english/screen/리드온150-3권_유닛5_TheImportanceOfFamily.html',
  'english/screen/리드온150-3권_유닛6_TheButterflyEffect.html',
  'english/screen/리드온150-3권_유닛7_SusiesTestTrick.html',
  'english/screen/리드온150-3권_유닛8_BodyArt.html',
];

self.addEventListener('install', (e) => {
  e.waitUntil(caches.open(CACHE).then((c) => c.addAll(FILES.map((f) => encodeURI(f)))).then(() => self.skipWaiting()));
});

self.addEventListener('activate', (e) => {
  e.waitUntil(caches.keys()
    .then((keys) => Promise.all(keys.filter((k) => k.startsWith(PREFIX) && k !== CACHE).map((k) => caches.delete(k))))
    .then(() => self.clients.claim()));
});

self.addEventListener('fetch', (e) => {
  if (e.request.method !== 'GET') return;
  const url = new URL(e.request.url);
  if (url.origin !== location.origin) return;
  // 인터넷이 되면 늘 새 파일, 안 되면 저장해 둔 파일
  e.respondWith(fetch(e.request, { cache: 'no-cache' }).then((res) => {
    if (res.ok) { const copy = res.clone(); caches.open(CACHE).then((c) => c.put(e.request, copy)); }
    return res;
  }).catch(() => caches.match(e.request, { ignoreSearch: true })
    .then((r) => r || (e.request.mode === 'navigate' ? caches.match('index.html') : Response.error()))));
});
