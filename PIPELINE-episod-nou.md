# Whyforia — procesul pentru un episod nou (de la subiect la upload)

> **Pentru Claude, în chatul nou:** citește întâi `CLAUDE.md` din `whyforia-core` (decizii, reguli, licențe), apoi acest fișier.
> Rescris pe 7 dec 2026 din procesul canalului-frate, pentru animație 2D fără prezentator: fără clipuri video generate,
> fără calendar de cotă Hugging Face. Tot ce e mai jos rulează pe CPU în GitHub Actions, cost $0.
> Cu proprietarul vorbești în română, scurt, cu rezultatul. Conținutul canalului e în engleză (US).

## 0. Repo-ul episodului

- Fiecare episod are repo-ul lui: `whyforia/whyforia-epNNN`. Uneltele comune stau în `whyforia/whyforia-core`.
- Episod nou = copiezi din `whyforia-core` în repo-ul episodului: `graphics/motion/engine.py`, `graphics/motion/toon.py`,
  `scripts/`, `sound/*.py`, `fonts/`, `.github/workflows/` și vocea (`voices/*.pt`, după ce există). Modelele din
  `_model_ep010/` rămân doar în core, ca exemplu de citit.
- Branch-uri: `main` (cod), `renders` (sunet final, cadre, rapoarte), `voice-tests` (replicile generate). Randările finale în
  Releases (`epNNN-render-N`). Media mare nu intră în git.
- Repo-urile `whyforia/*` sunt publice: nimic secret și nimic personal în fișiere sau loguri; workflow-uri doar
  `workflow_dispatch` / `push`, niciodată `pull_request`.
- `CLAUDE.md` al episodului are secțiunea 0 cu deciziile lui și se ține la zi după fiecare pas (commit + push).

## 1. Subiectul (măsurat, nu presupus)

- Cererea se măsoară pe YouTube din Chrome: pagina de căutare + `window.ytInitialData`, sugestiile de căutare.
- Pragul: subiectul intră în finală doar dacă 2–3 videouri de la canale diferite au peste 200k vizualizări pe el.
- Prima pagină pentru fiecare expresie se încadrează ca *blocată* (doar canale mari), *fără volum* sau *câștigabilă*
  (canale mici cu vizualizări mari). Subiecte de masă, nu de nișă. Fără teme cu stare negativă și fără miză.
- **Interes recent (obligatoriu, proprietarul, 9 dec 2026):** pe lângă cererea totală, subiectul intră în finală doar dacă
  e viu ACUM. Măsurat din Chrome (`ytInitialData` pe pagina de căutare) și trecut în `research/epNNN-topic.md`:
  1. **Viteza:** vizualizările videourilor mari pe temă se citesc de două ori, la câteva ore distanță (sau la o zi);
     ora și cifrele ambelor citiri intră în fișier. Dacă cresc doar cu zeci de vizualizări, tema e stinsă,
     oricât de mari ar fi totalurile.
  2. **Videourile din ultimele ~3 luni** pe aceeași temă/format: câte sunt și cât au strâns, separat pentru canale mari
     și canale mici/noi. Tema trece doar dacă și cele recente strâng: cel puțin un video recent peste ~100k, iar
     canalele mici/noi recente cu mii, nu zeci-sute. Dacă doar canalele deja mari mai prind și cele mici rămân la 1–3k,
     tema pică pentru noi.
  3. Un video viral vechi nu dovedește cerere actuală; contează ce se întâmplă acum.
  Exemplu (Siphon Files, Malone Lam): videouri de 5M, 3M, 2M, dar creșteau cu zeci de vizualizări în câteva ore, iar cele
  noi ale canalelor mici rămâneau la 1–3k → respins înainte de producție.
- **Ambalajul înainte de script** (`research/youtube-growth-advice-2026-12.md`, 9 dec 2026): în `research/epNNN-topic.md`
  intră 10–30 de titluri, 2–3 schițe de thumbnail din cod verificate la mărimea de telefon și cele 5 filtre de idee
  (fideli + ocazionali + noi; ușor de pus în thumbnail; nou; combină formate virale; entuziasm când îl povestești).
  Fără un thumbnail clar, subiectul cade. **Titlul final și thumbnail-ul ales (plus variantele pentru testul A/B) se
  stabilesc împreună, înainte de script** (proprietarul, 9 dec 2026); scriptul se scrie ca să îndeplinească exact promisiunea lor.
- Subiectul îl alege Claude din research; proprietarul primește rezumatul. Direcția canalului e decizia lui (CLAUDE.md, 4.5).

**Ancora canalului (10 dec 2026, din YouTube Insider „Variety content”):** subiectul intră sub fraza-misiune
„Whyforia explains the real *why* behind what your generation gets blamed for — and the future it's walking into. With data, not blame.”
În `research/epNNN-topic.md` se trec și: **testul „100 de canale”** (ar putea exista videoul pe alte 100 de canale? ce e doar al nostru?)
și, când canalul are date, ce arată fila **Audience** din Studio („ce mai urmărește publicul tău”).

## 2. Fișa de fapte

- `research/epNNN-facts.md`, cu surse numerotate S1…Sn, doar surse primare sau de referință.
- Unde faptul e în mișcare, replica spune „as of the date this video was made”.
- Teme de sănătate / sănătate mintală / bani: fără sfaturi, fără diagnostice, formulări prudente, surse la fiecare afirmație.

## 3. Scriptul

- `episodes/NNN-slug.md`, ~1.300–1.450 de cuvinte pentru 9–10 minute (peste 8 minute, fără umplutură).
- Replici scurte cu id (a1, a2…), scrise pentru ureche: propoziții scurte, contracții; cifre și date scrise în cuvinte;
  maximum 2–3 cifre rostite pe secțiune.
- Retenție (`research/retention-psychology.md`, `suspense-storytelling.md`): primele 30 s confirmă exact titlul și
  thumbnail-ul; rezultatul la început; un gol mic de informație per secțiune, închis mereu; relansare la 60–90 s;
  „dar / așa că” între scene; finalul revine la prima imagine; zero promisiuni neplătite.
- Expresia căutată e rostită în primele 30 s.
- **Scenariul primește cel mai mult timp din episod (regulă, 8 dec 2026).** Imaginea și vocea sunt ieftine la noi;
  subiectul și textul decid dacă videoul prinde. Minimum: un prim draft, apoi cel puțin două rescrieri complete
  (una pentru claritate și ritm, una pentru retenție), fiecare afirmație reverificată pe fișa de fapte. Nu se trece
  la voce în aceeași trecere în care s-a scris primul draft.
- Verificare: LanguageTool (`lt-check.yml`, `lang=en-US`) pe replici. Scriptul **nu așteaptă aprobarea proprietarului**.

**Formula scriptului (10 dec 2026):** teză (mitul) → dovadă → dovadă → dovadă → răsturnare („the part nobody tells you”)
→ concluzie care revine la prima imagine. Seria Gen Z: titlu „Why Gen Z… (It's Not X)”, personaje fixe **Dan și Maya**.
**Un singur experiment pe episod** (de ex. doar thumbnail-ul în A/B), cu metrica fixată dinainte (CTR la 48 h).

**Din analiza Kurzgesagt (10 dec 2026):** AI aproape mereu în unghi pe seria Gen Z; o poveste personală cu miză
(Dan și Maya trec prin ceva real, nu doar ilustrează cifre); la titlu, pe lângă formula seriei, o variantă scurtă și
tăioasă (3–7 cuvinte, afirmație cu emoție, „You”) pentru testul A/B; episoadele care merg primesc mai târziu o
„Updated Version” când apar date noi. Date: `research/kurzgesagt-2026-12-10.md`.

### 3b. Schița vizuală (înainte de orice cod de scenă)

- `plans/epNNN-visual.md`: pentru fiecare idee din script, **o metaforă vizuală** care explică ideea (nu „personaj +
  etichetă” care ilustrează fraza), plus trecerea către ideea următoare.
- Tot aici se aleg **5–10 scene-cheie** (deschiderea, vârful, finalul și momentele pe care se sprijină titlul și
  thumbnail-ul). Ele primesc vizibil mai multă muncă decât restul: mai multe straturi, animație proprie, mai multe
  runde de verificare pe cadre. Restul scenelor pot fi simple.
- Scenele se scriu după această schiță, nu direct din script.

## 4. Vocea (CPU)

- `sound/epNNN/epNNN_lines.json` = `[{"id": "a1", "text": "..."}]`, generat pe părți în paralel cu `tts-lines.yml`
  (`scripts/tts_lines.py`, ZONOS3-Mini; amprenta din `voices/whyforia_narrator_v1_embedding.pt` sau `WHY_VOICE`).
- Capcane ZONOS: replica terminată în „—” sau „…” își pierde ultimul cuvânt (se generează cu punct); nume greșite →
  seed nou, scriere pe silabe sau reformulare; la lipituri, fraza întreagă din aceeași replică, tăiată în liniște.
- `asr-check.yml` pe replicile curate, cu două modele (`medium.en`, `large-v3`). Problemă reală = ambele aud același
  cuvânt greșit sau un nume e greșit. Refaceri punctuale, în buclă, fără aprobare.

## 5. Mixul (CPU)

- `sound/epNNN/epNNN_mix.py` (model: `sound/_model_ep010/ep010_mix.py`, peste `sound/episode_mix.py`) →
  `renders:audio/epNNN_audio.m4a` + `graphics/motion/epNNN_full.timeline.json` (pe ea se sincronizează grafica).
- Master -14 LUFS, vârf ≤ -1,5 dBTP. Muzica doar în deschidere și în momentele-cheie, nu fundal continuu; intră lin
  (~3 s) și iese lin (~4–5 s), niciodată tăiată; sub explicații la ~-17 dB. Piesa de explicații: `curious_pluck`
  (`sound/heist_tracks.py`). Semnătura sonoră Whyforia e de făcut (nu se folosesc piesele-semnătură ale canalului-frate).
- **Muzica se plasează după ce imaginea e gata (regulă, 8 dec 2026):** momentele de muzică se aleg pe videoul montat,
  pe scenele-cheie din schița vizuală; puține, scurte, discrete, niciodată două piese deodată (verificare automată
  că nu se suprapun). Dacă mixul s-a făcut înainte de grafică pentru cronologie, planul muzicii se revizuiește după
  montaj și se pune cu remux, fără re-randare.
- `asr-mix.yml` pe mixul final, tot cu două modele.

## 6. Grafica (CPU)

- `graphics/motion/scenes_epNNN*.py` (scene = funcții `(ctx, t, d)`, desenate cu `toon.py`) + `epNNN.py` (montajul pe
  cronologie, cu `check()`: oprește randarea la scene sub 1 s, goluri, suprapuneri, design-uri repetate).
  Model complet: `graphics/motion/_model_ep010/`.
- Scenele urmează schița vizuală (3b): o metaforă pe idee; scenele-cheie lucrate cel mai atent.
- Reguli obligatorii (CLAUDE.md, secțiunea 6): orice obiect care se deplasează are fața în sensul mișcării; nimic
  static peste 1 s; fundalurile se mișcă mereu; subtitrările de pe ecran și eticheta de sursă stau în afara mișcării
  de cameră; fiecare scenă e unică; cartonul apare exact pe cuvintele lui și stă cât se vorbește despre el;
  `ctx.new_path()` înainte de `arc()`; `pop()` fără scară 0; Fredoka nu are ≈ ≤ → — ₿ și exponenți.
- Variabile: `WHY_SCALE` (1 = 1080p, 2 = 4K), `WHY_THEME` (gol = scenele pictează tot cadrul; `paper` = hârtie cu
  buline dedesubt), `WHY_HEAD` / `WHY_MONO` / `WHY_SERIF` (fonturi, implicit Fredoka).
- În sesiunea Claude nu există pycairo: structura se testează cu un modul `cairo.py` fals (`PYTHONPATH=/tmp/fake`,
  `python3 epNNN.py <timeline> --list`), iar imaginea reală doar prin workflow, cu `stills`.
- LanguageTool și pe textele de pe ecran (`lt-check.yml`, cu fișierele de scene).
- Kitul curent pentru personaje: `kit02.py` din `whyforia-ep002` (personaje cu gură, mers legat de sol, recuzită în
  mână). Se copiază de acolo în episodul nou.

### 6b. Mișcare, recuzită, încadrare (obligatorii, după feedbackul proprietarului din 9 dec 2026)

1. **Picioarele nu alunecă niciodată.** Mersul și alergatul sunt conduse de distanța parcursă pe sol, nu de ceas:
   `walk()` sau `draw(..., stride=distanța_parcursă, cycle=gait_cycle(...))`. Un `walk`/`run` fără `stride` oprește
   randarea (eroare în kit). Cine merge pe loc nu stă în acțiunea „walk”; cine stă pe loc nu se deplasează (nici
   „idle” care alunecă). Dacă personajul trebuie să alerge mult într-un cadru scurt, camera aleargă cu el și
   **solul se mișcă** (dungi, linii, obiecte), iar pasul se calculează față de sol.
2. Viteza și pasul se potrivesc: pași mici la viteză mică (cadență 1,2–1,9 pe secundă la mers, 2–2,8 la alergat),
   nu pași mari „în reluare”, nici mărunțiș rapid.
3. **Recuzita stă în mână**: se desenează din poziția mâinii (proprietăți ale personajului: `prop=`, inclusiv
   `("dumbbell", culoare, text)`), niciodată ca obiect separat care „imită” mișcarea mâinii.
4. **Nimic peste fețe**: etichete, bule de vorbire, cartoane, cifre, contoare, semne, cuvinte care zboară — toate
   ocolesc capul personajelor, pe toată durata scenei și după zoom-ul camerei. Bula stă lângă cap, cu coada spre gură.
5. **Textul încape în chenarul lui** (lățimea măsurată la cea mai lungă valoare a unui contor).
6. **Încadrare**: capetele nu sunt tăiate de marginea cadrului (în afara unui insert voit pe mâini/obiect); zoom-ul
   nu lasă să se vadă margini nedesenate; personajele nu stau suprapuse fața peste față.
7. **Niciun ecran gol** (telefoane, laptopuri): conținut în mișcare (`feed_phone`, `chat_phone`, `swipe_phone`).
8. Toate personajele au gură (`mouth=` diferit de `none`).
9. **Coatele se îndoaie doar în față** (proprietarul, 10 dec 2026): antebrațul nu trece niciodată de linia
   brațului întins spre spate („mână ruptă de la cot”), la nicio poză (shrug, wave, arms_up, balance). În kit:
   `_arm` limitează cotul la 0..2,7 rad; o poză nouă se verifică vizual din față și din profil, cu personajul
   întors în ambele direcții.
10. **Fiecare tăietură = un desen nou** (proprietarul, 10 dec 2026): „maximum 5 s pe scenă” înseamnă și grafic,
   nu doar ca timp. O replică mai lungă decât un cadru primește al doilea (al treilea) desen propriu, cu altă
   compoziție și alt conținut; **interzis** același desen reluat cu zoom, cu altă încadrare sau cu camera mutată.
   Montajul (`epNNN.check()`) oprește randarea la orice „reframe”. Scenariul și planul vizual se gândesc de la
   început cu câte o imagine la fiecare ~4 s de voce (inclusiv pauza de după replică).
11. Textele, cartoanele și baloanele nu acoperă capetele nici în timpul mersului (verifică poziția capului la
   început, mijloc și sfârșit, după zoom); `audit_frames.py` verifică text, cartoane și baloane.
12. Înainte de randare: `scripts/audit_frames.py <dir> scenes_epNNN <listă>` (text/carton peste fețe, capete tăiate,
   margini goale) + testul pe toate cadrele (nicio excepție) + foi de contact la 0,6 din fiecare desen, verificate
   vizual pentru: picioare, mâini și recuzită, fețe acoperite, ecrane goale.
13. **Fără oameni giganți lângă alți oameni** (proprietarul, 10 dec 2026, după ep. 004, scena agentului imobiliar de la
   3:05): toți oamenii care apar în aceeași scenă au aceeași mărime (aceeași scară, aceeași linie a solului); fără
   „perspectivă” care face un personaj mult mai mare decât altul. Un prim-plan e un cadru separat, nu un personaj
   mărit lângă alții mici. `audit_frames.py` semnalează „SCALE” când capetele din același cadru diferă cu peste 30%;
   orice semnalare se repară înainte de randare.

14. **Personajele stau pe ceva real** (proprietarul, 13 dec 2026, ep. 005 la 0:07, 2:17, 2:54, 3:27): cine e așezat
   are sub șezut un scaun, o canapea, un pat sau o bancă desenate în acel cadru, cu șezutul lipit de suprafață
   (nicio „poză de șezut” în aer, nici pe jumătate pe margine); picioarele ajung la podea sau atârnă natural de pe
   marginea patului. Cine „stă în pat cu telefonul” stă **întins** (sau sprijinit cu spatele de pernă), cu capul pe
   pernă, corpul pe saltea, telefonul în mână deasupra feței, ca un om real. `audit_frames.py` → „FLOAT” pentru
   orice personaj în poza de șezut fără mobilă sub el.
15. **Mâinile pe tastatură** (proprietarul, 13 dec 2026, ep. 005 la 0:41, problemă văzută în mai multe videouri):
   cine lucrează la laptop sau tastează pe telefon are mâinile pe tastatură / pe ecran, cu degetele mișcându-se
   mărunt (tastat), nu dă din mâini în aer. Laptopul stă în fața lui, la înălțimea mâinilor. `audit_frames.py` →
   „HANDS” când un laptop deschis e lângă un personaj ale cărui mâini nu sunt pe el.
16. **Textul mare se citește pe orice fundal** (proprietarul, 13 dec 2026, ep. 005 la 1:18, cifra „31%”): cifrele
   și titlurile mari au culoare deschisă (crem/alb sau culoare saturată) cu **contur gros închis** (≥ 6 px la
   1080p) și umbră; niciodată text închis pe fundal închis sau cerneală peste un inel/grafic închis. Contrast
   minim 4,5:1 față de fundalul de sub text (`audit_frames.py` → „CONTRAST”).
17. **Etichetele stau în cadrul lor și nu sunt tăiate de obiecte** (ep. 005 la 2:14: „DAN · 24” tăiat de rama
   ferestrei): eticheta are chenarul ei, pe un fundal liber, în afara oricărui obiect desenat peste.
18. **Vârsta se vede din desen** (ep. 005 la 3:44): părinții și bunicii au păr cărunt/alb sau chelie, ochelari,
   eventual riduri/umeri lăsați, alte haine; nu arată ca prietenii de 24 de ani ai personajelor. Scenele cu mai
   mulți oameni într-un pat/pe o canapea trebuie să aibă sens clar pentru spectator (cine sunt, de ce stau acolo).
19. **Oamenii în vehicule stau înăuntru** (ep. 005 la 4:10, Dan „peste” autobuz): în autobuz, mașină, tren se vede
   doar partea de sus a corpului prin geam, decupată de caroserie (personajul e desenat ÎNAINTEA caroseriei, cu
   geamul transparent), așezat sau ținându-se de bară; niciodată corpul întreg desenat peste vehicul.
   Unelte: `graphics/motion/posture.py` (`sit_on_bed`, `lie_in_bed`, `seat_chair`, `at_laptop`, `sofa_for`,
   `stool`, `big`), cu care scaunul/patul/canapeaua se desenează exact la înălțimea șezutului, iar textul mare are
   contur; `kit02` are `hair_style="granny"`, `wrinkles=True`, `glasses=True` pentru personaje în vârstă.
20. **Revizia completă, nu prin sondaj**: înainte de fiecare randare se verifică **fiecare desen** pe foi de contact
   (la 0,1, 0,5 și 0,9 din durată) după lista 1–20, iar orice scenă îndoielnică se redesenează, nu se lasă.
21. **Mâinile nu se mișcă degeaba** (proprietarul, 18 dec 2026): stau pe lângă corp; gest doar când scena îl cere.
22. **Obiectele stau corect în mână**: prinse de degete, în poziția în care le-ai ține în realitate; nimic lipit
   lângă mână sau plutind în dreptul ei.
23. **Niciun ecran gol**: TV, monitor, laptop, telefon, tabletă au mereu ceva pe ecran (imagine, meniu, mesaj,
   lumină în mișcare).
24. **Bebelușul ținut de un adult stă natural**: în brațe (o mână sub fund, una la ceafă/spate), în marsupiu lipit
   de piept sau în spate; capul lui sprijinit, picioarele în jos; niciodată „agățat” în aer lângă adult.
25. **Nimic nu plutește în aer fără motiv**: obiectele stau pe o suprafață, în mână sau cad vizibil.
26. **Scenele se îmbină perfect**: de la un cadru la altul, aceleași haine, aceeași cameră, aceleași obiecte la
   locul lor; fiecare scenă se analizează în detaliu înainte de previzualizare (lista 1–26).

### 5b. Vocea: sunet de studio, nivel constant (proprietarul, 13 dec 2026, după ep. 005)

- Fiecare replică trece prin lanțul de studio (`sound/voice_chain.py`, apelat din `load()` al mixului episodului): high-pass 70 Hz, curățare zgomot ușoară,
  EQ (corp 150–200 Hz, prezență 3–4 kHz, aer 10 kHz), de-esser, compresor 3:1, **normalizare per replică la același
  nivel** (−18 LUFS integrat pe replică, ±0,5 dB) înainte de mix, apoi limitare pe master la −14 LUFS.
- Verificare automată în mix: nivelul vocii măsurat pe ferestre de 3 s (LUFS short-term) nu variază cu mai mult de
  ±2 dB între replici; o replică în afara pragului se reface sau se reechilibrează.
- Muzica stă cu cel puțin 18 dB sub voce și se micșorează automat sub vorbire (ducking).

## 7. Randare și verificare

- `render-episode.yml`: `ep=epNNN`, `scale=1` → 1080p + previzualizare 720p în Release `epNNN-render-N`;
  `stills="10 95 300"` → doar cadre pe `renders:stills/`. Task lung: se pornește, se răspunde imediat, se verifică mai târziu.
- Verificare pe cadre, scenă cu scenă, cu corecturi în buclă fără aprobare: fără flash-uri sub 1 s, repetări, texte
  tăiate, glife lipsă, ecrane goale, obiecte care merg cu spatele, picioare care alunecă, recuzită desprinsă de mână,
  text sau obiecte peste fețe, capete tăiate (lista completă: 6b).
- După orice schimbare în `engine.py` / `toon.py` din core: `model-stills.yml`.

## 8. Pachetul de publicare

- Link 720p din Release pentru telefon.
- Titlu: 3–5 propuneri, una recomandată (`research/title-psychology.md`): afirmație, nu întrebare; 5–8 cuvinte;
  expresia căutată la început; un singur gol precis de curiozitate. Titlul final îl alege proprietarul.
- Thumbnail-uri desenate din cod, cu marionetele episodului (`thumbs-episode.yml`; model
  `thumbnails/_model_ep010/make_ep010_v3.py`); text de 3–5 cuvinte care completează titlul. Alege proprietarul.
- Descriere cu capitole și surse S1…Sn; tag-uri.
- Subtitrări: EN din cronologia vocii (`scripts/make_captions_ep010.py` ca model) + 14 limbi (ro, es, pt-BR, de, fr,
  it, pl, tr, ru, id, vi, hi, ja, ko; `scripts/build_captions_ep010.py` ca model). Traducerile nu sunt verificate de
  vorbitori nativi.

## 9. 4K și upload

- 4K (`scale=2`) doar cu acordul proprietarului. Fișierul mare îl alege el în fereastra de upload.
- În YouTube Studio: titlu, descriere, tag-uri, thumbnail, playlist, „AI use = Yes” (altered or synthetic content),
  fără promovare plătită, nu e pentru copii, English (United States), Education, locuri și concepte automate oprite,
  ecran de final, subtitrarea EN din fișierul nostru (înlocuiește draftul automat), apoi limbile.
- Parolele, codurile și verificările de cont rămân la proprietar.

## 10. La final

- `CLAUDE.md` (al episodului și, pentru decizii generale, cel din core) la zi, commit + push.
- Ce se întreabă: direcția, vocea, titlul și thumbnail-ul final, 4K, orice cost. Restul merge cap-coadă fără aprobări.
- Nimic care consumă cotă sau bani (Hugging Face ZeroGPU, Kaggle GPU, servicii plătite) fără „da” dat înainte.

**Ecran de final (obligatoriu, 10 dec 2026):** la fiecare upload, ultimele 20 s au elementul de abonare la canal + un video recomandat (sau playlistul seriei). Verificare după salvare pe pagina publică: `ytInitialPlayerResponse.endscreen` are un element CHANNEL și unul VIDEO.
