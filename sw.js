// Offline copy of the guide. Change the number whenever any file changes, so installed phones pick up the update.
const CACHE = 'kovil-v1.40.0';
const FILES = [
  './', 'index.html', 'manifest.webmanifest', 'icon.svg', 'icon-192.png',
  'data/temples.json', 'data/map.json', 'data/chidambaram.json', 'data/govindaraja.json', 'data/thillai-kali.json',
  'data/ilamaiyakkinar.json', 'data/anantheeswaran.json', 'data/thirunaraiyur.json', 'data/melakadambur.json',
  'data/srimushnam.json', 'data/vadalur.json', 'data/sirkazhi.json', 'data/vaitheeswaran.json',
  'data/thiruppunkur.json', 'data/thiruvenkadu.json', 'data/keezhaperumpallam.json', 'data/thirukkadaiyur.json',
  'data/thirunallar.json', 'data/manimadakovil.json', 'data/arimeyavinnagaram.json', 'data/thetriambalam.json',
  'data/semponseikovil.json', 'data/vanpurushothamam.json', 'data/vaikuntavinnagaram.json', 'data/manikkoodam.json',
  'data/devanarthogai.json', 'data/annankovil.json', 'data/kavalampadi.json', 'data/parthanpalli.json',
  'data/thiruvali.json', 'data/thirunagari.json', 'data/thadalan.json', 'data/thalachangadu.json',
  'data/indalur.json', 'data/therazhundur.json', 'data/sirupuliyur.json', 'data/gangaikonda.json',
  'data/suriyanar.json', 'data/kanjanur.json', 'data/thirunageswaram.json', 'data/kumbeswarar.json',
  'data/sarangapani.json', 'data/darasuram.json', 'data/swamimalai.json', 'data/alangudi.json', 'data/thingalur.json',
  'data/thanjavur.json', 'data/thiruvarur.json', 'data/oppiliappan.json', 'data/nachiyarkovil.json',
  'data/thirucherai.json', 'data/thirukannamangai.json', 'data/thirukannapuram.json', 'data/nathankovil.json',
  'data/velliyangudi.json', 'data/pullabhoothangudi.json', 'data/adhanur.json', 'data/kapisthalam.json',
  'data/koodalur.json', 'data/kandiyur.json', 'data/mamanikoil.json', 'data/srirangam.json',
  'data/thiruvanaikaval.json', 'data/samayapuram.json', 'data/rockfort.json', 'data/thiruvellarai.json',
  'data/thirupattur.json', 'data/vayalur.json', 'data/vekkali.json', 'data/viralimalai.json', 'data/koviladi.json',
  'data/ekambareswarar.json', 'data/kamakshi.json', 'data/varadharaja.json', 'data/kailasanathar.json',
  'data/vaikuntaperumal.json', 'data/mahabalipuram.json', 'data/kapaleeshwarar.json', 'data/parthasarathy.json',
  'data/vadapalani.json', 'data/thiruvanmiyur.json', 'data/thiruvalangadu.json', 'data/tiruttani.json',
  'data/srikalahasti.json', 'data/tiruvannamalai.json', 'data/thiruverkadu.json', 'data/mangadu.json',
  'data/thiruvallur.json', 'data/thiruvottiyur.json', 'data/thirukazhukundram.json', 'data/thiruporur.json',
  'data/vellore.json', 'data/sripuram.json', 'data/virinchipuram.json', 'data/thiruvalam.json',
  'data/sholinghur.json', 'data/vallimalai.json', 'data/madurai.json', 'data/thiruparankundram.json',
  'data/azhagar.json', 'data/pazhamudircholai.json', 'data/palani.json', 'data/pillaiyarpatti.json',
  'data/kundrakudi.json', 'data/vairavanpatti.json', 'data/thiruppathur.json', 'data/thirukoshtiyur.json',
  'data/piranmalai.json', 'data/thirumayam.json', 'data/srivilliputhur.json', 'data/avudaiyarkoil.json',
  'data/kudumiyanmalai.json', 'data/rameswaram.json', 'data/uthirakosamangai.json', 'data/thirupullani.json',
  'data/devipattinam.json', 'data/kothandaramar.json', 'data/nellaiappar.json', 'data/courtallam.json',
  'data/tenkasi.json', 'data/ilanji.json', 'data/panpoli.json', 'data/sankarankovil.json', 'data/papanasam.json',
  'data/kalugumalai.json', 'data/srivaikuntam.json', 'data/natham.json', 'data/pulingudi.json',
  'data/perungulam.json', 'data/devarpiran.json', 'data/aravindalochanar.json', 'data/thenthirupperai.json',
  'data/thirukkolur.json', 'data/alwarthirunagari.json', 'data/tiruchendur.json', 'data/suchindram.json',
  'data/kanyakumari.json', 'data/perur.json', 'data/avinashi.json', 'data/thirumuruganpoondi.json',
  'data/marudamalai.json', 'data/bhavani.json', 'data/kodumudi.json', 'data/tiruchengode.json', 'data/karur.json',
  'data/theerthamalai.json', 'data/dharmapuri.json', 'data/adhiyamankottai.json', 'data/hosur.json',
  'data/denkanikottai.json', 'data/penneswaramadam.json', 'data/namakkal.json', 'data/arapaleeswarar.json',
  'data/tharamangalam.json', 'data/sugavaneswarar.json', 'data/kottaimariamman.json', 'data/chidambaram-plan.json',
  'data/srimushnam-plan.json', 'data/vadalur-plan.json', 'data/sirkazhi-plan.json', 'data/vaitheeswaran-plan.json',
  'data/thiruvenkadu-plan.json', 'data/thirukkadaiyur-plan.json', 'data/thirunallar-plan.json',
  'data/manimadakovil-plan.json', 'data/arimeyavinnagaram-plan.json', 'data/thetriambalam-plan.json',
  'data/semponseikovil-plan.json', 'data/vanpurushothamam-plan.json', 'data/vaikuntavinnagaram-plan.json',
  'data/manikkoodam-plan.json', 'data/devanarthogai-plan.json', 'data/annankovil-plan.json',
  'data/kavalampadi-plan.json', 'data/parthanpalli-plan.json', 'data/thiruvali-plan.json',
  'data/thirunagari-plan.json', 'data/thadalan-plan.json', 'data/thalachangadu-plan.json', 'data/indalur-plan.json',
  'data/therazhundur-plan.json', 'data/sirupuliyur-plan.json', 'data/gangaikonda-plan.json',
  'data/suriyanar-plan.json', 'data/thirunageswaram-plan.json', 'data/kumbeswarar-plan.json',
  'data/darasuram-plan.json', 'data/swamimalai-plan.json', 'data/alangudi-plan.json', 'data/thanjavur-plan.json',
  'data/thiruvarur-plan.json', 'data/oppiliappan-plan.json', 'data/nachiyarkovil-plan.json',
  'data/thirucherai-plan.json', 'data/thirukannamangai-plan.json', 'data/thirukannapuram-plan.json',
  'data/nathankovil-plan.json', 'data/velliyangudi-plan.json', 'data/pullabhoothangudi-plan.json',
  'data/adhanur-plan.json', 'data/kapisthalam-plan.json', 'data/koodalur-plan.json', 'data/kandiyur-plan.json',
  'data/mamanikoil-plan.json', 'data/srirangam-plan.json', 'data/thiruvanaikaval-plan.json',
  'data/samayapuram-plan.json', 'data/rockfort-plan.json', 'data/thiruvellarai-plan.json',
  'data/thirupattur-plan.json', 'data/vayalur-plan.json', 'data/vekkali-plan.json', 'data/viralimalai-plan.json',
  'data/koviladi-plan.json', 'data/ekambareswarar-plan.json', 'data/varadharaja-plan.json',
  'data/kailasanathar-plan.json', 'data/vaikuntaperumal-plan.json', 'data/mahabalipuram-plan.json',
  'data/kapaleeshwarar-plan.json', 'data/parthasarathy-plan.json', 'data/vadapalani-plan.json',
  'data/thiruvanmiyur-plan.json', 'data/thiruvalangadu-plan.json', 'data/tiruttani-plan.json',
  'data/srikalahasti-plan.json', 'data/tiruvannamalai-plan.json', 'data/thiruverkadu-plan.json',
  'data/mangadu-plan.json', 'data/thiruvallur-plan.json', 'data/thiruvottiyur-plan.json',
  'data/thirukazhukundram-plan.json', 'data/thiruporur-plan.json', 'data/vellore-plan.json',
  'data/sripuram-plan.json', 'data/virinchipuram-plan.json', 'data/thiruvalam-plan.json', 'data/sholinghur-plan.json',
  'data/vallimalai-plan.json', 'data/madurai-plan.json', 'data/thiruparankundram-plan.json', 'data/azhagar-plan.json',
  'data/pazhamudircholai-plan.json', 'data/palani-plan.json', 'data/pillaiyarpatti-plan.json',
  'data/kundrakudi-plan.json', 'data/piranmalai-plan.json', 'data/thirumayam-plan.json',
  'data/srivilliputhur-plan.json', 'data/avudaiyarkoil-plan.json', 'data/kudumiyanmalai-plan.json',
  'data/rameswaram-plan.json', 'data/uthirakosamangai-plan.json', 'data/thirupullani-plan.json',
  'data/devipattinam-plan.json', 'data/kothandaramar-plan.json', 'data/nellaiappar-plan.json',
  'data/courtallam-plan.json', 'data/tenkasi-plan.json', 'data/sankarankovil-plan.json', 'data/papanasam-plan.json',
  'data/kalugumalai-plan.json', 'data/srivaikuntam-plan.json', 'data/tiruchendur-plan.json',
  'data/suchindram-plan.json', 'data/kanyakumari-plan.json', 'data/perur-plan.json', 'data/avinashi-plan.json',
  'data/thirumuruganpoondi-plan.json', 'data/marudamalai-plan.json', 'data/bhavani-plan.json',
  'data/kodumudi-plan.json', 'data/tiruchengode-plan.json', 'data/karur-plan.json', 'data/theerthamalai-plan.json',
  'data/dharmapuri-plan.json', 'data/adhiyamankottai-plan.json', 'data/hosur-plan.json',
  'data/denkanikottai-plan.json', 'data/penneswaramadam-plan.json', 'data/namakkal-plan.json',
  'data/arapaleeswarar-plan.json', 'data/tharamangalam-plan.json', 'data/sugavaneswarar-plan.json',
  'data/kottaimariamman-plan.json',
  'fonts/baloo-thambi-la.woff2', 'fonts/baloo-thambi-ta.woff2', 'fonts/tiro-tamil-la.woff2', 'fonts/tiro-tamil-ta.woff2',
  'photos/nataraja.webp', 'photos/g-tank.webp', 'photos/g-night.webp', 'photos/g-roof.webp', 'photos/g-dancers.webp',
  'photos/g-mangrove.webp', 'photos/g-north.webp', 'photos/g-morning.webp', 'photos/g-elephant.webp',
  'photos/sambandar.jpg',
  'photos/s/chidambaram.webp', 'photos/s/thillai-kali.webp', 'photos/s/thirunaraiyur.webp',
  'photos/s/melakadambur.webp', 'photos/s/srimushnam.webp', 'photos/s/vadalur.webp', 'photos/s/sirkazhi.webp',
  'photos/s/vaitheeswaran.webp', 'photos/s/thiruppunkur.webp', 'photos/s/thiruvenkadu.webp',
  'photos/s/keezhaperumpallam.webp', 'photos/s/thirukkadaiyur.webp', 'photos/s/thirunallar.webp',
  'photos/s/gangaikonda.webp', 'photos/s/suriyanar.webp', 'photos/s/kanjanur.webp', 'photos/s/thirunageswaram.webp',
  'photos/s/kumbeswarar.webp', 'photos/s/sarangapani.webp', 'photos/s/darasuram.webp', 'photos/s/swamimalai.webp',
  'photos/s/alangudi.webp', 'photos/s/thingalur.webp', 'photos/s/thanjavur.webp', 'photos/s/thiruvarur.webp',
  'photos/s/srirangam.webp', 'photos/s/thiruvanaikaval.webp', 'photos/s/samayapuram.webp',
  'photos/s/ekambareswarar.webp', 'photos/s/kamakshi.webp', 'photos/s/varadharaja.webp', 'photos/s/mahabalipuram.webp',
  'photos/s/kapaleeshwarar.webp', 'photos/s/parthasarathy.webp', 'photos/s/tiruttani.webp',
  'photos/s/srikalahasti.webp', 'photos/s/tiruvannamalai.webp', 'photos/s/madurai.webp',
  'photos/s/thiruparankundram.webp', 'photos/s/azhagar.webp', 'photos/s/pazhamudircholai.webp', 'photos/s/palani.webp',
  'photos/s/pillaiyarpatti.webp', 'photos/s/srivilliputhur.webp', 'photos/s/avudaiyarkoil.webp',
  'photos/s/rameswaram.webp', 'photos/s/uthirakosamangai.webp', 'photos/s/nellaiappar.webp',
  'photos/s/courtallam.webp', 'photos/s/tiruchendur.webp', 'photos/s/suchindram.webp', 'photos/s/kanyakumari.webp',
  'photos/s/perur.webp'];

self.addEventListener('install', e => {
  e.waitUntil(caches.open(CACHE).then(c => c.addAll(FILES)).then(() => self.skipWaiting()));
});
self.addEventListener('activate', e => {
  // Only ever delete this app's own old caches.
  e.waitUntil(caches.keys()
    .then(ks => Promise.all(ks.filter(k => k.startsWith('kovil-') && k !== CACHE).map(k => caches.delete(k))))
    .then(() => self.clients.claim()));
});
self.addEventListener('fetch', e => {
  const u = new URL(e.request.url);
  if (e.request.method !== 'GET' || u.origin !== location.origin) return;
  // Network first, so timings are fresh when online; the saved copy when there is no signal.
  e.respondWith(fetch(e.request).then(r => {
    if (r.ok) { const copy = r.clone(); caches.open(CACHE).then(c => c.put(e.request, copy)); }
    return r;
  }).catch(() => caches.match(e.request, { ignoreSearch: true })
    .then(r => r || (e.request.mode === 'navigate' ? caches.match('index.html') : Response.error()))));
});
