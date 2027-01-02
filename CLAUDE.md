# Kovil Thunai (கோயில் துணை)

A free Tamil and English guide to the temples of Tamil Nadu, for the owner's own use first.
It grows area by area. All 200 temples have full guides: those of Chidambaram and Sirkazhi, the eleven Divya Desams of Thirunangur and five more round them, those of Kumbakonam and Thanjavur with the Divya Desams and the big Shiva temples round them, the Nataraja temples of Konerirajapuram, Chepparai, Karisoolnthamangalam, Karuvelankulam and Kattarimangalam, of the
Divya Desams between Kumbakonam and Thiruvarur (Oppiliappan, Nachiyar Kovil, Thirucherai, Thirukannamangai, Thirukannapuram, Nathan Kovil), of
the Nagapattinam side (Soundararaja Perumal, Neelayadakshi, Sikkal, Kannangudi), of Tiruchirappalli and the nine round it
(Rockfort, Thiruvellarai, Thirupattur, Vayalur, Vekkali Amman and Kamalavalli at Uraiyur, Uttamar Kovil, Anbil and Viralimalai), of Madurai and the country round it (Palani, Srivilliputhur, Pillaiyarpatti and the six round it: Kundrakudi,
Vairavanpatti, Thiruppathur, Thirukoshtiyur, Piranmalai, Thirumayam; Avudaiyarkoil,
Kudumiyanmalai), of Rameswaram and the coast before it (Uthirakosamangai, Thirupullani, Devipattinam, the Kothandaramar
temple), of the far south (Tirunelveli, Courtallam, Tiruchendur, Suchindram, Kanyakumari) and the nine Nava Tirupati below Tirunelveli, of the Tenkasi side (Tenkasi, Ilanji, Panpoli,
Sankarankovil, Papanasam, Kalugumalai), of the Kongu country (Perur, Marudamalai, Avinashi, Thirumuruganpoondi, Bhavani,
Kodumudi, Tiruchengode, Namakkal, Kolli Hills, Tharamangalam, Salem (two), Karur), of the Dharmapuri side (Theerthamalai, Dharmapuri, Adhiyamankottai, Hosur,
Denkanikottai, Penneswaramadam), of the Vellore side (Vellore Fort, Sripuram, Virinchipuram, Thiruvalam, Sholinghur, Vallimalai), of Chennai (four),
the country round it (Thiruverkadu, Mangadu, Thiruvallur, Thiruvottiyur, Thirukazhukundram, Thiruporur) and Kanchipuram (thirteen), of the rest of the north (Tiruvannamalai, Thiruvalangadu, Tiruttani, Srikalahasti), and one or two in each district that had none (Kuchanur, Veerapandi, Ooty, Siruvachur, Melmalayanur, Thiruvakkarai, Vaniyambadi). A new temple may start as
a short entry: `tools/tests/bare.cjs` keeps that page tested.

**Live at https://temple.pediaos.com**, by GitHub Pages from the `main` branch, root folder: a push to `main` goes live.
`CNAME` holds the address (at Hostinger: CNAME `temple` to `drvigneshn.github.io`), and `.nojekyll` must stay. Every file
here is public: no passwords or private details. The app began in the folder `kovil/` of `drvigneshn/cbc`. This is its
home now; do not change that old copy.

Plain HTML, CSS and JavaScript. No build step, no libraries, no accounts. The only thing sent
anywhere is one anonymous visit per opening, to the owner's GoatCounter (`visits` in `index.html`), from the live address only.

**Read `DESIGN.md` before changing anything a person sees.**

## What is where
| File | Holds |
|---|---|
| `index.html` | The app. No temple is written into it. Its addresses: `#today`, `#map`, `#list`, `#diary`, `#circuit-<id>`, `#<temple>`, `#<temple>-<part>` and `#<temple>-<section>` (`PARTS`). No element may have one of these as its `id`: the browser would scroll to it |
| `DESIGN.md` | How it should look and behave, and why |
| `data/temples.json` | Every temple's short entry with its opening hours, the areas, circuits, start towns and festival dates |
| `data/<id>.json` | One full guide |
| `data/<id>-plan.json` | Its drawings to scale: temple plan and town map, in metres from the temple's centre |
| `data/map.json` | The state map. `dist` the borders between the 38 districts, `dn` their names: English, Tamil, x, y and how far a name may move and stay inside |
| `sw.js` | Offline copy. `FILES` lists what is kept |
| `tools/check.mjs`, `tools/test.cjs` | The checks |

## Adding or changing a temple
1. **Short entry**: one line in `temples.json`. `n` name, `m` name on the map, `s` one sentence, `d` deity (a key of
   `DEITY` in `index.html`: `navagraha` is the Sun of Suryanar Kovil, `nine` are all nine planets), `a` area,
   `ll` latitude and longitude, `stn` nearest main station and km, `o` the opening hours, `f` the big festivals, `src` the
   sources (all three below), `wiki` the exact article titles `[English, Tamil]` (one string if there is only an English article),
   `img` a photo (see below), `rk` which name wins when the map is crowded, `k` other spellings people type.
2. **Full guide**: copy `data/thirunallar.json` (`data/chidambaram.json` has more in it than most temples need), change
   `id`, and set `"guide": true` on its line in `temples.json`. Its `src` there is then no longer needed. See below.
   It needs `puja`, the times of the pujas, and `pujar`, their sources (leave out both where there is no worship, as at the
   Shore Temple, and where the sources give no times that agree, as at Srikalahasti); its hours stay in `temples.json`.
   Leave out any part the temple does not need (`acts`, `verse`, `rahas`, `walk`, `stories`, `links`, `trips`,
   `checks`, `plan`): that section then simply does not appear.
3. Festival dates go in `events` in `temples.json`, in date order. A festival that comes again next year keeps its name
   word for word: the app then shows only the next one. Of 2028 only the days that the calendar fixes are in; cars, weddings
   and flags wait for the temples' own lists.
4. Add new files to `FILES` in `sw.js`, and raise the number in `CACHE` there with **every** change to any file.
   That number is what sends the update to phones.
5. Run `node tools/check.mjs`, then `node tools/test.cjs`. Words after the second run only some parts: `hours`, `floor`
   (loading, double text, focus, names, first screen), `guide`, `phone`, `maps` (the names on the drawings). Look at the
   page on a phone width in both languages.

### Writing a full guide
Keep to the measure of the ones that are there: 5 to 9 `facts`, 2 to 4 `tips`, 2 to 6 `special`, 2 to 6 `stories`, 1 to 3
`trips`. Only Chidambaram has more. Say a thing once: what stands in `special` is not told again in a story.
- `plan`: `true` for its own drawing, or the name of another temple in the same town, whose town map is then shown
  (the four small temples of Chidambaram use `"plan": "chidambaram"`). Leave it out if the map data has no building there.
- `walk` with a plan is the walk drawn on it. Without one it is a numbered list: use it for the order of worship that
  the temple's custom gives (Vadalur, Melakadambur, Thirunallar, Devipattinam), or for what to look for on the way in
  (Thiruvalangadu, Srikalahasti, Avudaiyarkoil, Kudumiyanmalai, Thirupullani, Kothandaramar, the five of the far south, Perur, Vadapalani, Thiruvanmiyur, Srivaikuntam, Alwarthirunagari,
  Vairavanpatti, Thiruppathur, Thirukoshtiyur, Piranmalai, Thirumayam). A stop of a drawn walk
  that is no building has no `b`: a hall on the steps of Palani, the garden of Srivilliputhur.
- `rahas` is one story that changes when a button is pressed. One in a guide at the most, and only where the temple is
  known for it. In most guides it is two carvings, before and after, named in `pair`: `file` (photos/<temple>, then
  `-0-` or `-1-` and `relief.webp` or `stone.webp`), `w`, `h`, `deep` as for `stone`, and `glow` [x, y, radius] for a
  light that belongs to the second one. `lamp` in `index.html` lets the one grow out of the other. They are made with
  `tools/relief/pairs.py <temple> 1.15`, one function each that is called with o=0 and o=1, and put into the guides
  with `tools/relief/addpairs.py`. Only the curtain of Chidambaram
  is a flat drawing. The gods and saints wear no mark on the forehead: the schools
  differ on it. The hill and the towers of Tiruvannamalai are to scale in the carving too.
  Srikalahasti shows lamps, not the sanctum, and behind the doors of Azhagar Kovil are steps and lamps, for
  there is no image. The king at the music stone of Kudumiyanmalai is nobody's portrait: the stone does not name him.
- On a tip, `d` is a list of dates worked out beforehand (Pradosham): the page shows the next three. `w` is an hour that
  moves with the day of the week (Rahu kalam): seven spans, Sunday first. The page marks today.
- `reach.rail.line` is `"main"` for the stops of the main line, or a list of the same shape with the temple's own station
  put in, as at Suryanar Kovil. Leave it out if the station is on neither.
- `links` are groups of connected temples: `town`, a story trail, a circuit (`c`), those tied by a story, those nearby.
  The first group that is not `town` is open. Each temple says in a few words what ties it.
- `go` on a story leads to another temple. The text of the story must say why.
- A stop of a trip is `[temple or [en, ta, latitude, longitude], km from the stop before]`. A third item `[en, ta]` is its
  name in that trip, for a temple whose name on the map is that of its town (Ekambareswarar inside Kanchipuram).
- `verse`: `by` names the poet, the work and the number of the verse, and ends with "Translated for this guide." in English.
- `events`: `d` is the day. With `d2` it is a span of days, or, one day apart and joined by "/", two days of which the temple
  decides one: the app then says "today or tomorrow", "in 5 or 6 days". With `on`, a list, it comes on each of those days
  and not between them; `d` is the first of them and `d2` the last. `big` is 1 for the great ones and 2 for a day that the
  whole state knows (Azhagar in the Vaigai): of several on one day the front page names the greater, then the one of the
  better-known temple (`known` in `data/temples.json`, in order, then `rk`). An event shows its sources only if it has a line of text, `x`. Dates worked out here and not
  announced by the temple are named as such in `festnote`. `year` holds what comes every year, the small feasts together
  in one row, "Also kept".
- `srcnote` says on what day the pages were read, and which could only be read through web search.
- Healing is told as what people believe, never as a promise.
- A label on a town map is `[x, y, name, anchor, dx, dy, dot]`: `x` and `y` in metres, `dx` and `dy` already in the drawing's
  own units. An eighth item is the id of the temple that the label stands for, when it goes by another name there. Look at
  the map in both languages: Tamil names are longer and cover the streets first.
- A town map can also have `walls` (ring walls with people living between them, as at Srirangam and Thiruvanaikaval), `canal`,
  a `floor` of its own when it shows the temple with fewer buildings than the plan, and `hill`: outlines of the ground above
  one height after another, the lowest first, taken from the heights that NASA measured (SRTM). A `-plan.json` with `town` and
  no `b` is a town map without a plan of the temple (Thiruvalangadu, Tiruttani, Srikalahasti, Pillaiyarpatti, Avudaiyarkoil,
  Kudumiyanmalai, Thirupullani, Devipattinam, Kothandaramar, the five of the far south, Perur, Vadapalani, Thiruvanmiyur, Srivaikuntam,
  Kundrakudi, Piranmalai, Thirumayam, Tenkasi, Sankarankovil, Papanasam, Kalugumalai). It can be as wide as an island: that of the Kothandaramar
  temple is 27 km wide, the sea is one of its `ponds`, and the bar is 5 km. That of Srivaikuntam shows all
  nine Nava Tirupati and serves the nine guides (`"plan": "srivaikuntam"`);
  that of Kundrakudi serves Vairavanpatti, Thiruppathur and Thirukoshtiyur too, and that of Tenkasi serves Ilanji and Panpoli.
- A plan can have a `hill` too, and `ways`: `[["path"|"rail"|"rope", d], ...]`, the other ways up (Palani). The lines of a plan
  wider than 480 m grow with it, and one wider than 700 m has a bar of 200 m. On a plan narrower than 130 m (Kailasanathar,
  Vaikunta Perumal) they shrink, and the bar is 20 m. A `town` without `roads` takes those of the plan.

### The diary
A visitor's own notes and photos. They are kept in the browser (IndexedDB `kovil-thunai`, stores `visits` and `photos`) and
never sent; the shape is written above `const books` in `index.html`. Do not rename the database or change the shape
without a step that carries the old visits over: they exist nowhere else.
**A browser keeps them for one web address only.** If the site moves to another address, everyone who has a diary must
first press "Save a copy" at the old address and then "Bring back a copy" at the new one.

### Opening hours
Every temple has them, the full guides too: `"o": {"h": [[who, address, hours, more], ...], "tel", "x", "vary", "on"}`.
- **One record for each source, with the hours exactly as that source gives them.** Never an average, never a guess.
  `who` is a key of `hours.by` at the top of `temples.json`, which names the source and its kind. `address` is the page read.
- **How to be sure of them.** First the official page: the temple's own site, its page at the HR&CE Department
  (`tid=` in the address), the Archaeological Survey, Incredible India. Then a second source that did not copy the first,
  usually the Dinamalar directory. Private travel sites only when there is nothing better, and marked `blog`.
- `hours` is `06:00-12:30 16:00-21:00` in 24 hours. `more` is only for days or seasons that differ:
  `{"d": {"4": "06:00-21:00"}}` for weekdays (0 Sunday to 6 Saturday), `{"s": ["12-16", "01-14", "05:00-12:30 16:00-20:30"]}`
  for a season from one day to another.
- The app compares the sources by itself. It gives as the temple's hours those that all of them give, and draws the hours
  that only some give paler. It never says "open now" or "closed": the owner does not want it. It shows every source with its own hours, and whether it is official.
- Where no source gives the hours, as at Karisoolnthamangalam, `h` is `[]` and `x` must say so. The page then says "Not published anywhere we looked". Never fill in a guess.
- `tel` is the temple office's landline from an official page. `x` is a short note `[en, ta]`, only if needed.
  `vary` is `[from, to]`, dates between which the hours change daily (Srirangam). **Renew those dates every year.**
  `only` names the weekdays on which a shrine opens at all, 0 for Sunday (Siruvachur, `"15"`).
  `on` is the day on which this temple's hours were read, if that was not the day in `hours.checked`.
- When hours are read again, change `hours.checked`, the date shown beside them, and take out `on`. If a visit or a call
  shows that a source is wrong, take that record out.

### Festivals and sources of a short entry
- `f` is a list of one to three festivals: `{"n": [en, ta], "m": [3, 4], "x": [en, ta]}`. `m` holds the English months
  (1 to 12) the festival can fall in, in order; December to January is `[12, 1]`. `x` is a short note, only if needed.
  A festival without fixed months, such as Sani Peyarchi, has `x` and no `m`. The "Festival in" menu over the
  list is built from `m`, and so is the count beside each month.
- `src` lists where the entry's facts come from, and the page shows it under "Sources": `"wiki"` stands for the English
  article named in `wiki`; anything else is `[name, https address, type]`, with a type from `TYPE` in `index.html`
  (`gov`, `news`, `press`, `ency`, `blog` ...). A short entry without `src` does not pass the checks.
- A festival's months come from the Tamil month a source names, or from the dates it was held on in recent years.
  They are a guide for planning. The exact date moves every year, so the temple's own calendar decides.

### Photos
- `photos/<id>.webp`, 960 pixels on the longer side, for the temple's page. `photos/s/<id>.webp`, a 152 pixel square, for
  the list. The small ones belong in `FILES`. A phone keeps the big ones after they are first seen.
- The record: `"img": {"src", "w", "h", "alt": [en, ta], "cap": [en, ta] if it needs one, "by", "lic", "u", "crop": 1 if cut}`.
  `by` is the photographer, `lic` the licence, `u` the photo's own page on Wikimedia Commons. The app shows all three.
  A small phone cuts the photo to about half its height and keeps the top, which suits a tower. If something else must
  stay, add `y`, how far down it is, from 1 (top) to 100 (bottom).
- A full guide can also have `view`, the photo beside the facts, and `img` on any item of `special`, `tips`, `stories` and
  the stops of `walk`.
- A drawing of our own can stand where a photo would: an SVG in `photos/`, with a `cap` that says what it was drawn from, and
  without `by`, `lic` and `u` (`tiruvannamalai-faces.svg`, the three outlines of the hill).
- A picture with `stone` is a carving lit by a lamp that moves. In a temple without a photograph it is `photo`, and stands at the top as well;
  otherwise it is `acts.pic`. `deep` is [lowest point, range, width, height] of the drawing. The files are made in `tools/relief` (needs numpy,
  scipy, Pillow): `lib.py` carves, `kit.py` has the figures, `scenes.py` one function per temple, and a few temples have a file of their own.
  `add.py` puts the files and the texts into the guide. Every carving shows what only that temple has, and its `cap` says that it is a drawing.
- No toilets on the town maps: the owner does not want them there.
- Only the owner's own photos, CC0, public domain, CC BY and CC BY-SA. Look at the photo and its page before using it.
  A photo under CC BY-SA stays under that licence after it is cut or resized.
- Wikimedia turns away programs that fetch its photos without naming someone it can write to. The owner has not agreed to
  that, so do not fetch photos there by program. The best way to more pictures is the owner's own camera.

Shapes used throughout: text is always `["English", "தமிழ்"]`; `r` lists source keys; `m` lists links to watch or read.
A story has `g` legend or history, and `k`: `trad` tradition, `rec` on record, `diff` accounts differ.

## Rules for the content
- **Every fact has a source.** Prefer government pages, court records, museums, scholars and inscriptions, then
  newspapers. Mark a blog as a blog. If only a weak source has it, leave it out or say who says it.
- **Legend is told as legend**, respectfully. History is told as history. Where accounts differ, say so.
- Popular claims that measurements or records do not support go under "Is it true?", without mockery.
- On disputes over who runs a temple, give only what a court ordered and when. Take no side.
- **Crisp**: one to three short sentences an item. Both languages must carry the same facts.
- Quote a Tamil text only after checking it against a reliable edition.
- One Tamil spelling for one word, everywhere but in verses and in titles of other people's pages: சந்நிதி, பூஜை (but பூசாரி),
  பழனி, வடபழனி, பிராகாரம், ராஜகோபுரம், மகா சிவராத்திரி, குடமுழுக்கு, லட்சுமி, முக்தி, இராமர், இராவணன், இராமேஸ்வரம்,
  இராசராசர், இராசேந்திரர், இராமானுசர், விஜயநகர, மராட்டியர், அர்த்தசாமம். No doubled letter after மற்ற. ஓர் before a vowel.
- Timings, trains and dates go stale. Update `checked`, and say in `srcnote` how the sources were read.
- Follow the temple's own rules on photography. The sanctum and the Rahasyam are never shown, and no recognisable
  person is the subject of a photo.

## Still to do
- The Wikipedia articles, for the guides and for every short entry, were opened and read in full between 24 and 28 December
  2026. So was every other page the 79 newer guides rest on, except those of the HR&CE Department and the few that a guide
  names in its `srcnote`. The guide to Chidambaram itself is older: its other sources were read through web search
  summaries. Open them and correct the texts.
- Opening hours: the HR&CE Department's site refuses automated visits, so its hours were read through web search. Open
  each page and compare. Twenty-seven temples have no official source yet: thillai-kali, ilamaiyakkinar, thirunaraiyur,
  melakadambur, srimushnam, sirkazhi, thiruppunkur, keezhaperumpallam, suriyanar, kanjanur, avudaiyarkoil, kudumiyanmalai,
  devipattinam, kothandaramar, vairavanpatti, thiruppathur, thirukoshtiyur, piranmalai, thirumayam, and all the
  Nava Tirupati but alwarthirunagari.
  A call to the temple office settles them.
- The videos were chosen by title and channel, not watched.
- The Tamil needs a native reader's proofreading.
- Festival dates from 2027 on were worked out from the star and moon positions. Replace them with the temple's own
  dates when they are announced.
- The Chitra Sabha of Courtallam was shut for repairs in the reports of 2026. Look for word that it has opened, then change
  the first tip there.
- Perur: the new car should run on 19 March 2027. Ask the temple too whether phones may be carried in again, switched off.
- Passenger trains came back to the Peralam – Karaikal line in 2026. Ask which of them stop at Thirunallar.
- Twenty-seven temples have no photo in the list. For govindaraja, ilamaiyakkinar, anantheeswaran, thiruvalangadu and
  kudumiyanmalai no good free one was found; for thirupullani, devipattinam, kothandaramar, kailasanathar, vaikuntaperumal,
  vadapalani, thiruvanmiyur, the nine Nava Tirupati and the six round Pillaiyarpatti none could be fetched (see Photos). The owner's own would do.

## Next areas, in this order
Krishnapuram, Tenkasi, Ilanji, Uvari, Thiruvadavur, Thirupunavasal,
Marudamalai, Avinashi, Thirumuruganpoondi, Uppur and Sethukarai are only named in
trips so far.
Good temples of Chennai and Kanchipuram that the app does not have yet: Kumarakottam;
Thiruvottiyur, Thirupporur.

Pages that proved good for this: the Dinamalar temple directory (custom, festivals, legends), Tamil and English Wikipedia,
the district sites, S. R. Balasubrahmanyam's books on the Chola temples at wisdomlib.org (inscriptions), Project Madurai
(hymns), DT Next's reports (trains). The HR&CE Department's site and Tamil Nadu Tourism's refuse automated visits.

## Credits that must stay
- Map data © OpenStreetMap contributors and Overture Maps Foundation, under the Open Database License. The files made
  from it (`data/map.json`, `data/*-plan.json`) are offered under the same licence. Coastline: Natural Earth, public domain.
  Heights of the hills: SRTM, NASA, public domain.
- Fonts: Baloo Thambi 2 and Tiro Tamil, SIL Open Font License (`fonts/OFL.txt`).
- Photos from Wikimedia Commons: photographer, licence and link are in each `img` record and shown under the photo.
- `photos/nataraja.webp` (object 39328) and `photos/sambandar.jpg` (object 75960): The Metropolitan Museum of Art, public domain.
