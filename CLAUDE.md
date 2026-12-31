# CLAUDE.md — Whyforia (predare completă, 7 dec 2026)

Acesta e fișierul de context al canalului **Whyforia**. Orice sesiune Claude care deschide repo-ul îl citește primul.
**Regula de bază: după fiecare decizie nouă, actualizează acest fișier (secțiunea 2 și Jurnalul) și fă commit + push.**

Documentul are două părți:
- **Partea A — Whyforia:** ce s-a discutat, ce e decis, ce e făcut, ce urmează.
- **Partea B — Siphon Files:** tot ce s-a învățat și construit pe canalul-frate (unelte, grafică, voce, sunet, randare, YouTube Studio, costuri, licențe, capcane), cu drumul exact către fișierele din repo-urile `siphonfiles/*`, de unde se copiază.

---

# PARTEA A — WHYFORIA

## 1. Ce e Whyforia

Al doilea canal YouTube al proprietarului, **separat complet de Siphon Files**: explicații animate 2D, fără prezentator pe ecran, în limba engleză, în stilul canalului EverythingProfessor (desen plat, contur gros, culori pline, personaj simplu cu mimică exagerată, „Every X Explained”). Referința e doar de stil; personajele și desenele sunt ale noastre.

| | |
|---|---|
| Nume | **Whyforia** (acceptat de proprietar) |
| Handle YouTube dorit | `@whyforia` (liber la verificarea din 7 dec 2026; canale mici cu nume apropiat: Whyriad, Whyarium) |
| Canal YouTube | **creat 8 dec 2026**: [@whyforia](https://www.youtube.com/@whyforia), Channel ID `UCgdApVzQvy1oKNw61mcGtkw`, brand account separat; avatar, banner, watermark (tot videoul), descriere, cuvinte-cheie, țara România, „not made for kids”, implicit la upload: Education + English (UK) |
| GitHub | organizația **`whyforia`**: `whyforia/whyforia-core` (unelte comune, repo-ul ăsta) și `whyforia/whyforia-ep001` (primul episod, gol) |
| Aplicația GitHub „Claude” | instalată pe organizația `whyforia`, toate repo-urile (7 dec 2026); push verificat |
| Limba conținutului | engleză |
| Limba de lucru cu proprietarul | **română** |
| Domeniu, mărci | neverificate încă |

## 2. Stadiu și decizii (se ține la zi)

| Data | Decizie / stadiu |
|---|---|
| 2026-11-30 | Research „canale care cresc repede” (`siphon-core/research/fast-growing-channels-2026-11.md`): formate pe care le putem produce cu motorul 2D + voce, fără prezentator: geografie explicată și „Every level of X explained”. Nicio decizie |
| 2026-12-06 | Ideea inițială a proprietarului: canal „How it works?” doar în desen animat (cum merge un calculator cuantic, o mașină, cum se face un avion), pe orice domeniu (istorie, geografie, informatică, aeronautică, inginerie). A întrebat și de realism 3D la nivel Animagraffs și de modele 3D proprii de vândut pe CGTrader: rămas la stadiu de idee, fără plan |
| 2026-12-06 | Cerințe: **personaj-marionetă 2D refolosibil** și **voce nouă de narator american** (din 7 dec: britanic), făcută în ZONOS3 Voice Studio, **nu vocea lui Thomas** |
| 2026-12-06 | Research dedicat: `siphon-core/research/second-channel-research-2026-12.md` (rezumat în secțiunea 4) |
| 2026-12-06 | Vocea: primele 3 candidate (vesele, „Happy ×4”) **respinse**. Proprietarul vrea **narator calm de documentar, bărbat matur (40+), american**. Își alege singur vocea în Voice Studio. **Nealeasă încă** |
| 2026-12-06 | A oscilat (animațiile pe Siphon Files cu vocea lui Thomas vs. canal nou); seara a revenit: formatul EverythingProfessor (psihologie / curiozitate, „Every X Explained”) se potrivește unui canal separat, nu Siphon Files |
| 2026-12-07 | **Decizie: pornim Whyforia.** Întâi spațiu separat pe GitHub, apoi canalul. Proprietarul a creat organizația și cele două repo-uri; Claude a instalat aplicația și a împins primul commit |
| 2026-12-07 | Acest document de predare scris, ca discuția să continue într-o sesiune nouă |
| 2026-12-07 | **`whyforia-core` populat** (pasul 2 din secțiunea 3) din `siphon-ep010` și `siphon-core`, după lista din secțiunea 12: motorul, kitul toon, marioneta, scripturile, sunetul, workflow-urile, fontul, research-ul, candidatele de voce, `PIPELINE-episod-nou.md` rescris pentru Whyforia. Motorul curățat: fără temele și marca Siphon, variabile `WHY_*`. Fără Thomas (nici referință, nici amprentă), fără scripturi, fără date personale. Detalii în secțiunea 12 |
| 2026-12-07 | **Vocea: accent britanic, nu american** (proprietarul, 11:27; înlocuiește cerința din 6 dec). Rămâne: engleză, narator calm de documentar, bărbat matur, **altă voce decât Thomas**. Unealta de pe Hugging Face: în curs de ales (comparația în secțiunea 5) |
| 2026-12-07 | **Vocea aleasă (proprietarul, 21:21): B** = Cillian + accent England 1.5 + deep 2 + vârstă +0,6 + studio 4 + Calm ×4 + **Pace maxim** (run 4 din `voice-design.yml`). Presetul: `voices/whyforia_narrator_v1.json`. Producția vocii: CLI-ul oficial ZONOS3 pe CPU în Actions, cu presetul (`scripts/tts_lines.py`, `tts-lines.yml`), gratuit |
| 2026-12-07 | **Direcția „Predicții verificate” adăugată ca opțiunea 5** (proprietarul, 23:23), pornind de la videoul Before the Gurus despre Michio Kushi. Research de cerere făcut: `research/predictions-format-2026-12-07.md`. Subiect mare candidat: AI 2027 |
| 2026-12-07 | **Regulă de lucru (proprietarul, 23:51):** ce discutăm și nu are obiecții = acceptat și notat pentru planul final; **producția nu pornește până la acceptul lui explicit** (23:30: „doar vorbim”). |
| 2026-12-07 | Ep. 001 în discuție: **AI 2027**, unghiul „povestea întoarcerii”, dramatic cu final care sperie prin **tensiune** (nu șoc), scene ≤ 5 s, muzică de tensiune continuă, personaje noi doar pentru episod, **fără mascotă Whyforia**. Planul: `plans/ep001-ai2027-plan.md` |
| 2026-12-07 | Constatat: `whyforia/whyforia-core` și `whyforia/whyforia-ep001` sunt **publice** (runner-ele standard sunt gratuite; tot conținutul e vizibil). Rămâne așa până decide proprietarul altfel |
| 2026-12-09 | **Regulă nouă pentru research-ul de subiect (proprietarul, 9 dec 2026, 20:53): pe lângă cererea totală, subiectul intră în finală doar cu INTERES RECENT**, măsurat pe YouTube din Chrome (`ytInitialData` pe pagina de căutare) și trecut în `research/epNNN-topic.md`: (1) **viteza**: vizualizările videourilor mari pe temă se citesc de două ori, la câteva ore sau o zi distanță; dacă cresc doar cu zeci, tema e stinsă, oricât de mari ar fi totalurile; (2) **videourile din ultimele ~3 luni** pe aceeași temă/format: câte sunt și cât au strâns, separat canale mari vs. canale mici/noi; tema trece doar dacă și cele recente strâng (țintă: cel puțin un video recent peste ~100k, iar canalele mici/noi recente cu mii, nu zeci-sute); dacă doar canalele mari mai prind, iar cele mici rămân la 1–3k, tema pică pentru noi; (3) un video viral vechi nu dovedește cerere actuală. Motiv: la Siphon Files, Malone Lam (videouri de 5M, 3M, 2M) era stins: videourile mari creșteau cu zeci de vizualizări în câteva ore, cele noi ale canalelor mici rămâneau la 1–3k; respins înainte de producție. Detalii: `PIPELINE-episod-nou.md`, pasul 1 |
| 2026-12-09 | **Sfaturi de creștere de la marii creatori „YouTube despre YouTube”** (cererea proprietarului, 21:16): `research/youtube-growth-advice-2026-12.md` (Paddy Galloway, MrBeast, Film Booth, Colin and Samir, Jenny Hoyos, vidIQ, Kurzgesagt; abonați măsurați 9 dec). Aplicăm: (1) ideea + titlul + 2–3 schițe de thumbnail **înainte de script**, subiectul cade dacă nu are un thumbnail clar la mărimea de telefon; (2) cele 5 filtre de idee ale lui Paddy în `research/epNNN-topic.md`; (3) formate dovedite mutate pe subiectele noastre („cunoscut, dar neașteptat”); (4) thumbnail cu un punct focal (o față mare de personaj), 2–4 cuvinte, test A/B la fiecare video, refacere dacă CTR < ~4% la 48 h; (5) prima imagine = scena din thumbnail, harta episodului la 15–30 s, re-captare la jumătate, final scurt după ultima dezvăluire; (6) serii cu playlist propriu pentru spectatorii care revin; (7) bancă de idei `research/idea-bank.md`. Nu luăm: față pe cameră, colaborări, postare zilnică |
| 2026-12-09 | **Ep. 003 ales (proprietarul, 21:39): „Gen Z și munca în era AI”** (de ce tinerii nu-și mai găsesc primul job), după scanarea `research/topic-scan-2026-12-09.md` (model: Hawk Live Economics, 25k abonați, 2,0M + 1,8M în 1–2 luni). Repo `whyforia/whyforia-ep003`: `research/ep003-topic.md` (20 de titluri, 3 schițe de thumbnail). Confirmarea finală după citirea 2 (viteza) |
| 2026-12-09 | **Titlul final se alege odată cu thumbnail-ul, înainte de script** (proprietarul, 21:46): la etapa de subiect nu ajung doar 10–30 de titluri-candidat; se stabilesc împreună titlul final și thumbnail-ul ales (+ variantele pentru testul A/B), apoi se scrie scriptul. La ep. 003 titlul se alege din cele 20 din `ep003-topic.md` după fișa de fapte (ce rulează deja nu se oprește) |
| 2026-12-10 | **Vizibilitatea la upload (proprietarul, 11:51): de acum videourile se urcă direct ca unlisted sau public, niciodată privat** (privat ascunde videoul și cere pași în plus). La pasul Visibility din Studio se alege Unlisted, dacă proprietarul nu spune Public |
| 2026-12-10 | **Reguli din „Variety content on YouTube – Do this first” (YouTube Insider, Kyle Monahan + Rene Ritchie; proprietarul, 13:02: „ține cont de ele în toate videourile viitoare”):** (1) **ancora canalului / fraza-misiune:** „Whyforia explains the real *why* behind what your generation gets blamed for — and the future it's walking into. With data, not blame.” Fiecare subiect nou trebuie să intre sub ea; (2) **format de show recognoscibil:** seria „Why Gen Z… (It's Not X)” = mit → date → partea cinstită → concluzie; titlu în aceeași formă; (3) **personaje fixe:** Dan și Maya sunt personajele recurente ale seriei Gen Z (de la ep. 004); personajele secundare se schimbă; (4) **formula de script:** teză (mitul) → dovadă → dovadă → dovadă → răsturnare („the part nobody tells you”) → concluzie care revine la prima imagine; (5) **testul „100 de canale”:** la fiecare subiect, în `research/epNNN-topic.md`: „ar putea exista videoul ăsta pe alte 100 de canale?”; răspunsul trebuie să numească ce e doar al nostru (povestea animată cu personajele fixe, sursele verificate, partea cinstită); (6) **experimente cu o singură variabilă** pe episod (de ex. doar thumbnail-ul în test A/B), cu metrica fixată dinainte (CTR la 48 h); (7) fila **Audience** din Studio („ce mai urmărește publicul tău”) se citește la research-ul de subiect, când există destule date |
| 2026-12-10 | **Reguli din analiza Kurzgesagt (proprietarul, 17:58: „trece regulile în regulile canalului”; date în `research/kurzgesagt-2026-12-10.md`):** (1) **AI aproape mereu în unghi** pe seria Gen Z (cele mai mari hituri recente ale lor: AI 24M, 11M, 8,9M); (2) **titluri scurte și tăioase** (3–7 cuvinte, afirmație cu emoție tare, „You”), testate ca variantă A/B lângă formula „Why Gen Z… (It's Not X)”; (3) **poveste personală cu miză**: Dan și Maya trec printr-o situație reală, nu doar ilustrează cifre (poveștile reale: 21M, 9,1M); (4) **puține videouri, fiecare foarte bun** (regula din 8 dec rămâne); (5) **versiuni actualizate** ale episoadelor care merg, când apar date noi. Nu copiem ritmul lor rar: un canal nou are nevoie de mai multe încercări |
| 2026-12-10 | **Regulă (proprietarul, 23:13): fiecare video are ecran de final în ultimele 20 s cu elementul de abonare la canal + un video recomandat** (verificat pe ep. 001, 002, 003: toate îl au). Se pune la upload, înainte de publicare; se verifică pe pagina publică (`ytInitialPlayerResponse.endscreen`: un element CHANNEL + unul VIDEO) |
| 2026-12-13 | **Reguli noi după previzualizarea ep. 005 (proprietarul, 15:45: „să nu se mai repete vreodată”):** personajele așezate stau pe mobilă desenată (pat, scaun, canapea), nu în aer; în pat cu telefonul = întins, cap pe pernă; mâinile pe tastatură la laptop/telefon; cifrele și titlurile mari deschise la culoare cu contur gros închis; etichetele nu sunt tăiate de obiecte; părinții/bunicii desenați vizibil bătrâni; oamenii în vehicule stau înăuntru (decupați de caroserie); revizie a fiecărui desen înainte de randare; vocea cu lanț de studio și nivel constant (±2 dB). Detalii: `PIPELINE-episod-nou.md` 5b și 6b.14–20 |

| 2026-12-15 | **Research de thumbnail (proprietarul, 00:25)**: `research/thumbnail-research-2026-12-15.md` (66 de videouri ≥80k din nișă vs ale noastre, CTR 2,8–4,8%). Reguli noi de la ep. 006: fundal luminos saturat; acuzația din titlu între ghilimele, 1–3 cuvinte, alb + un cuvânt galben; un personaj fix cu capul ~45% din cadru și emoție exagerată; un obiect-metaforă mare din fișa de fapte; cadru plin; 3 variante în Test & Compare (2 texte pe aceeași imagine + o imagine diferită). Aplicat pe ep. 003, 004, 005 (teste noi cu 3 variante) |
| 2026-12-16 | **Regulă (proprietarul, 10:39): la orice subiect propus se verifică și ce se caută ACUM**, nu doar vizualizările videourilor: Google Trends cu căutarea pe YouTube (SUA, ultimele 7 zile, termenul vs. alternative), sugestiile YouTube și „Trending now”. Termenul din titlu trebuie să fie unul căutat în prezent. Prima aplicare: `research/diagnosis-and-ep006-topic-2026-12-16.md` („neuralese” stins în căutare, „ai 2027” constant) |
| 2026-12-16 | **Regulile de animație repetate de proprietar după previzualizarea ep. 006 (19:00, „să le știi de acum încolo”), obligatorii la fiecare video, fără excepție:** (1) **orice personaj are gură** — și oamenii, și personajele AI (agenții kit27 au `agent_mouth`, `talk=` când vorbesc); (2) **mersul e legat de sol**: oamenii se desenează DOAR cu `kit02.Char` + `kit02.walk` (stride), niciodată marioneta veche `kit27.Person` (fără gură, picioare care aleargă în gol, coate inversate); (3) **coatele doar în față**; (4) **mâinile stau pe lângă corp** (`idle`) când personajul nu face ceva anume; gest (`point`, `reach`, `talk`) doar unde scena o cere; (5) **textul nu iese niciodată din chenar** — se verifică cu `scripts/audit_text_boxes.py` (+ calendarul își micșorează eticheta singur); (6) înainte de orice previzualizare: `audit_frames.py` + `audit_text_boxes.py` fără erori și foi de contact cu toate cadrele, privite; (7) vocea: QA pe două modele și pe cuvintele cu încredere mică (`voice_qa.py`: `low_both`), cea mai clară variantă din mai multe dube per replică |
| 2026-12-18 | **Reguli de grafică (proprietarul, 18 dec 2026, 13:05: „să nu mai faci greșeli de grafică”), obligatorii la fiecare video:** (1) personajele **nu dau din mâini degeaba**: mâinile stau pe lângă corp, gest doar unde scena îl cere; (2) **obiectele stau corect în mâini** (prinse de degete, la locul lor, nu lipite/plutind lângă mână); (3) **orice TV, monitor, telefon sau alt ecran are ceva pe el** (imagine, meniu, mesaj, lumină în mișcare), niciodată ecran gol; (4) **bebelușul ținut de un adult stă natural**: în brațe (susținut sub fund și la ceafă), în marsupiu pe piept sau în spate, lipit de corp, nu agățat în aer; (5) **nimic nu plutește degeaba în aer**: obiectele stau pe masă, pe podea, pe raft, în mână sau cad cu motiv; (6) **fiecare scenă grafică se analizează în detaliu** pe foi de contact (început, mijloc, sfârșit) înainte de previzualizare, iar scenele se îmbină perfect între ele (aceleași haine, aceeași cameră, aceleași obiecte la locul lor de la un cadru la altul) |
| 2026-12-18 | **Lecții din revizia ep. 008 (după reclamația proprietarului, 18:55):** (1) înainte de a trimite orice previzualizare, Claude verifică singur TOATE cadrele la început, mijloc și sfârșit, pe foi de contact din randarea reală, nu doar mijlocul; (2) bebelușii se desenează cu față de bebeluș (cap rotund mare, trăsături mici), nu cu capul unui personaj adult micșorat; (3) o masă în fața unui personaj așezat are față (fustă/față de masă) la înălțimea taliei, ca picioarele să nu treacă prin ea; (4) orice obiect stă pe ceva (podea, pervaz, masă) — inclusiv în cadrele întunecate; (5) `kit27.outline()` doar setează creionul: se apelează `ctx.stroke()` după el, altfel calea rămasă e umplută de următorul fill |

| 2026-12-18 | **Brațele personajelor (proprietarul, 20:17):** niciodată tuburi groase fără cot; fiecare braț are braț + antebraț care se îngustează, cot vizibil îndoit spre exterior, manșetă și mână cu degetul mare și degete (model: `whyforia-ep008/graphics/motion/people08.py`, `arm` + `hand_shape`). Un braț pus pe umerii altcuiva trece prin spatele gâtului și capului, nu peste față |
| 2026-12-25 | **Formatul de titlu pentru toate videourile viitoare (proprietarul, 16:43): „CUVÂNT | An Animated Short Film”** — un cuvânt, o cifră sau o expresie de 1–3 cuvinte, cu majuscule, care stârnește curiozitate fără să numească subiectul (ex. „8 YEARS | An Animated Short Film”, ep. 007); cuvântul trebuie să fie spus/arătat în video (promisiune plătită). Motiv (măsurat 25 dec): DISCIPLINE 7,8M, LUST VS LOVE 2,9M, 1 MINUTE 1,5M, DOPAMINE 709k în ~2 luni, iar titlurile care numesc direct subiectul („PHONE ADDICTION | …”) au zeci–sute de vizualizări. Thumbnail-ul în același spirit: noapte, o singură sursă de lumină pe fața personajului, personajul mare, fără text sau cu 1–2 cuvinte care NU repetă titlul. Înlocuiește formula „Why Gen Z… (It's Not X)” la titluri |
| 2026-12-25 | **Ambalaj nou pentru episoadele vechi (proprietarul, 17:33: „pune-le”)**, după testul de feed la mărime de telefon (`thumbnails/night_v1/feed_test_phone.jpg`, `make_night_v1_ep002_003_004.py`): ep. 002 = test A/B titlu + thumbnail (vechiul vs „THREE METRES | An Animated Short Film” + „JUST SAY HI.”); ep. 003 = „112 APPLICATIONS | An Animated Short Film” + „NOBODY READ IT.”; ep. 004 = „NOT YET | An Animated Short Film” + „WHEN?”. Testele A/B vechi de thumbnail de pe ep. 003/004 oprite. Ep. 001 și 006 neatinse (001 are cel mai bun CTR, 4,7%; 006 pierde oamenii în video, nu la click). Câștigătorii formatului AU text (1–3 cuvinte, uriaș, alb cu contur negru): textul nostru trebuie să ocupe ~60% din lățime. Studio: la un test A/B care rulează, „Upload file” din meniul miniaturii cere ștergerea testului; selectorul nativ de fișier se interceptează din JS (`HTMLInputElement.prototype.click`), apoi `file_upload` pe input |
| 2026-12-25 | **Direcție nouă în research (proprietarul, 17:33): povești de tipul „cum am pierdut X”** (oamenii sunt fascinați de eșecul altora). Citirea 1: `research/failure-stories-2026-12-25.md` |
| 2026-12-30 | **Ep. 009 „ALMOST” (pariuri sportive), făcut peste noapte la cererea proprietarului (01:11):** film complet, `whyforia-ep009`, Release `ep009-render-2`, 8:39. Nepublicat; titlul, miniatura și publicarea sunt ale proprietarului. Observat la research: videourile recente în formatul „X \| An Animated Short Film” făceau 0,2–3k, deci titlul se testează A/B |
| 2026-12-30 | **Ep. 010 „411 DAYS” și ep. 011 „BEDROOM 3”, făcute la aceeași cerere (01:11).** 010: atingerea și singurătatea, `whyforia-ep010` (8:04). 011: casa blocată între generații, spusă de casă, `whyforia-ep011` (cererea: 1M în 2 zile, 983k în 6 zile pe subiect). Nepublicate |
| 2026-12-30 | **Ep. 012 „TEN DAYS”** (femeia care își antrenează înlocuitorul AI): `whyforia-ep012`, 8:39, Release `ep012-render-3`. Ep. 011 final: `ep011-render-2`. Recuzita de birou (`office.py`) și părul nou („bob”, „bun”) sunt în ep. 012. Lecție: după `git push` se așteaptă câteva secunde înainte de dispatch, altfel rularea ia commitul vechi |
| 2026-12-30 | **Ep. 013 „OFF DUTY”** (copilul care traduce la doctor): `whyforia-ep013`, 8:20, Release `ep013-render-1`. Titlu recomandat la persoana I. Proprietarul (09:50): după ce se termină ce e început, nu se mai pornesc subiecte noi. Ep. 009–013 așteaptă publicarea |
| 2026-12-30 | **Personajele nu mai stau împietrite:** în `people08.py` respiră, clipesc și își mișcă ușor capul, iar fiecare scenă înaintează lin cu 2%. Pornit de la testul `freezedetect` pe ep. 010 (planuri de 3–4 s complet înghețate). Test obligatoriu înainte de randare: două cadre la 0,5 s distanță trebuie să difere la fiecare scenă. Kitul curent: `people08`, `touch`, `home`, `lucky` în `graphics/motion/` || 2026-12-30 | **4K pentru ep. 009–013** (proprietarul, 11:10): `ep009-render-4`, `ep010-render-3`, `ep011-render-3`, `ep012-render-4`, `ep013-render-2`, verificate. Nepublicate |
| 2026-12-30 | **Cele 5 Short-uri de anunț (ep. 009–013) sunt PUBLICE** (proprietarul, 14:09; urcate de el, completate de Claude): linkuri și texte în `shorts/texte.md`. La publicarea fiecărui film: „video asociat” = filmul |
| 2026-12-30 | **Publicare progresivă (proprietarul, 14:28):** nu se mai fac publice mai multe videouri sau Short-uri deodată. Totul se urcă **unlisted**; fiecare devine public pe rând, doar când spune proprietarul. Cele 5 Short-uri deja publice rămân așa |
| 2026-12-31 | **Tot ce era gata e urcat (proprietarul, 00:01): ep. 008 GTA 6 `3ELopKtmwbI`, unlisted.** Unlisted: 010 `gkhM8iCP1sE`, 011 `k7tXi-LbwBs`, 012 `c0whEqIszUw`, 013 `Z3TyDpI5Sis`, toate cu ecran de final; 009 `PMf5Vyj04rI` e public. Un film mare se urcă fără fereastră: bucăți de 90 MB pe un branch temporar, lipite în pagină (File din mai multe Blob), apoi branch-ul se șterge |
| 2026-12-31 | **Naratorul îndeamnă la abonare (proprietarul, 23:28):** în filmele viitoare, o singură frază (cel mult 5 s), imediat după un moment interesant, scrisă în scenariu de la început; plus una scurtă pe ecranul de final. Filmele deja urcate rămân neatinse. Regula completă: `reconstituit-core/docs/adr/013-indemnul-la-abonare.md` |
## 3. Ce urmează (în ordine)

> ✅ Ep. 004 („Why Gen Z Isn't Having Kids”) e PUBLIC din 15 dec 2026, 00:01 (`LvVwkpXYK8I`). Ep. 005 e gata (4K `whyforia-ep005` Release `ep005-render-4`), de urcat la 3–4 zile după ep. 004.

1. **Două decizii de la proprietar** (singurele lucruri de întrebat):
   - **direcția de pornire** (secțiunea 4.5): „Your Life as Every Rank/Level of X” cu personaj animat (recomandarea din research) sau „Every X Explained” pe minte și curiozități (cererea cea mai mare, cel mai aglomerat) sau „How it works” (ideea lui inițială);
   - ~~vocea naratorului~~ ✅ aleasă 7 dec 2026: **B** (secțiunea 5).
2. ✅ **Făcut 7 dec 2026** (detalii în secțiunea 12; verificarea pe imagine: workflow `model-stills.yml`). ~~Populează `whyforia-core`~~ din repo-urile Siphon Files (lista exactă în secțiunea 12): motorul `engine.py`, kitul `toon.py`, marioneta, uneltele de voce/ASR/LanguageTool, sunetul, subtitrările, workflow-urile. **Nimic din conținutul Siphon Files** (fără Thomas, fără scripturi, fără brand) și **nicio dată personală a proprietarului**.
3. **Identitate vizuală din cod** (PIL / Cairo, pe CPU): avatar 800x800, banner 2560x1440 cu textul în zona sigură 1546x423, watermark 150x150, stil de thumbnail. Modele: `siphon-core/brand/make_banner.py`, `siphon-ep010/thumbnails/make_ep010_v3.py`.
4. **Canalul în YouTube Studio** (Chrome cu extensia Claude): creare ca brand account separat, handle `@whyforia`, descriere, cuvinte-cheie, țară, limbă, avatar, banner, watermark, playlist. Parolele, codurile de verificare și verificarea prin telefon rămân la proprietar.
5. ✅ **Vocea gata (7 dec 2026, 21:56):** referința `voices/whyforia_narrator_v1_reference.mp3` (42 s, 6 fraze, toate 100% la ASR, raport în `voices/reference/`) + amprenta clonată `voices/whyforia_narrator_v1_clone_embedding.npy` (192-d), trimise proprietarului. Producția: `tts-lines.yml` cu presetul. Capcană: acțiunea compusă locală (`.github/actions/…`) a dat `startup_failure`, pașii stau direct în workflow.
6. **Episodul 001** în `whyforia/whyforia-ep001`, după procesul din secțiunea 11.

## 4. Research-ul pentru al doilea canal (măsurat pe YouTube, 30 nov și 6 dec 2026)

Fișierele complete: `siphon-core/research/second-channel-research-2026-12.md`, `fast-growing-channels-2026-11.md`, `documentary-channels-2026-12.md`, `title-psychology.md`, `retention-psychology.md`, `suspense-storytelling.md`. De copiat în `whyforia-core/research/`.

### 4.1 Cererea pe formate
| Format | Exemple (canal, vizualizări) |
|---|---|
| „Every X Explained” | Every Way You Can Be Fossilized (Dumb Doggo) 10,9M · How Every Infamous Dictator Died (Scribble Scholar) 10,6M · Every Reality Glitch You Can't Explain (Brainosophy) 8,0M în 6 luni · Every Mental Disorder (EverythingProfessor) 6,7M · Every Feeling You Can't Name (Brainosophy) 5,0M · Every Sleeping Position (EverythingProfessor) 4,2M · Every Tornado Type (Disasters Explained) 3,7M într-o lună |
| „Every Level of X” | Every Level of Hell (Paint Explainer) 7,4M · Levels of Wealth (Casually Explained) 13,5M · Every Level of Intelligence (Plain & Paint) 2,6M · Every Level of Dreaming (Decoded Minds) 4,5M în 4 săptămâni |
| „Your Life as Every Rank” | Mexican Cartel (The Life Outline) 7,7M · MS-13 3,8M · Italian Mafia (Hypothetically) 3,0M · CIA Black Ops (POV Tales) 2,8M · Illuminati 2,2M · Yakuza 1,9M · Samurai 1,3M · Ant Colony 1,0M · Dark Web Hacker 0,7M |
| „Psychology of people who…” | Gen X (Big Brain Explains) 6,1M · Discipline (PsychToons) 5,7M · People Who Love Staying Home 3,2M |
| Geografie explicată | Geography Unmapped (creat 3 nov 2026, 8 videouri): un video de 534k în 3 săpt.; Lie of the Land 133k; Land & Consequence 236k |

### 4.2 Canalele și viteza de creștere
| Canal | Abonați | Videouri | Vizualizări | Cont creat |
|---|---|---|---|---|
| The Paint Explainer | 2,02M | 173 | 331M | iul 2023 |
| EverythingProfessor | 724k | 111 | 64,5M | ian 2025 |
| Simple Paint | 557k | 147 | 128M | 2017 |
| Hypothetically | 344k | 42 | 32,9M | oct 2023 |
| PsychToons | 245k | 157 | 32,3M | 2015 |
| The Life Outline | 92,5k | 16 | 13,0M | ian 2026 |
| Urban Planner Explained | 61,2k | 64 | 7,03M | iul 2025 |
| Brainosophy | 57,4k | 3 | 14,1M | apr 2026 |
| Decoded Minds | 57,3k | 65 | 15,0M | 2023 |
| Plain & Paint | 46,5k | 12 | 5,6M | feb 2025 |
| W.I.S.E (omuleți desenați) | 14,5k | 64 | 1,56M | mai 2026 |

Copii eșuate: VisiFact (0,8k–7k pe video), The Smart Bro 2,6k, Say it clearly 568, o clonă Paint Explainer cu 219.

### 4.3 Concluzii
- Formatul e **dominat de hituri**: un canal nou poate prinde (Brainosophy: 3 videouri → 57k abonați), dar majoritatea copiilor rămân la sute de vizualizări. Diferența o fac **subiectul și thumbnail-ul**, nu volumul.
- Același titlu („Every Level of Wealth Explained”) merge de la 52 la 152k vizualizări: titlul singur nu ajunge.
- Forma la persoana a doua („Your Life as…”, „How X Treats You at Every Level”) apare în videourile cele mai mari.
- Temele cu stare negativă fără miză (singurătate, sărăcie) nu prind.
- Abonații vin încet: ~1 abonat la 200–300 de vizualizări.
- Subiecte de masă, nu de nișă.

### 4.4 Riscul principal: politica YouTube „inauthentic content”
- 15 iul 2025: „repetitious content” devine „inauthentic content” (producție în masă, șablon cu variație mică).
- Ian 2026: 16 canale cu 35M abonați închise. Iul 2026: trei categorii nemonetizabile (generic/repetitiv/șablon; „unsatisfying or off-putting”; persoane AI pe teme sensibile: sănătate, finanțe, juridic).
- The Paint Explainer (liderul formatului) a fost semnalat în noiembrie 2026 și s-a rezolvat după ~o săptămână; și-a pus în descriere că desenele le face un om.
- **Apărarea noastră:** desen și animație proprii, diferite de la video la video; scenariu verificat cu surse; fără slideshow de imagini AI; fără 5 videouri pe săptămână la început; psihologia/sănătatea mintală sunt teme sensibile, tratate cu grijă.
- RPM: cifrele publice sunt din bloguri de marketing, nemăsurate; nu se folosesc la decizii.

### 4.5 Unghiuri posibile (de ales de proprietar)
1. **„Your Life as Every Rank/Level of X” cu un personaj animat** (recomandat în research): cerere verificată, intrați noi care cresc cu puține videouri, subiecte nesfârșite (organizații, istorie, profesii, animale). Un personaj care „trăiește” fiecare treaptă = mișcare reală, deci diferențiere și apărare la „șablon”. Se potrivește cu marionetele deja făcute.
2. **„Every X Explained” — mintea și corpul** (vise, sentimente, somn): cererea cea mai mare, cel mai aglomerat, aproape de teme sensibile. Numele „Whyforia” se potrivește cel mai bine aici.
3. **„Every Level of X” — curiozități întunecate** (iad, inteligență, bogăție, dark web): cerere mare, dominat de Paint Explainer.
4. **„How it works”** (ideea inițială: calculator cuantic, mașină, avion): Exploded Works face asta în 3D (15,7k abonați, 19 videouri, 2,61M); în 2D nu am măsurat cererea.
5. **„Predicții verificate”** (adăugat de proprietar, 7 dec 2026): o predicție concretă, cu an, verificată punct cu punct, pe surse (cărți, reviste, rapoarte, interviuri tipărite), fără înregistrările altora. Cerere măsurată: `research/predictions-format-2026-12-07.md` (Before the Gurus 4,78M cu 14,9k abonați; Doodle Brain, 212 abonați, 95k pe „AI 2027”). Subiectul mare al momentului: **AI 2027**.

## 5. Vocea Whyforia (aleasă: B, 7 dec 2026)

- **Vocea finală „Whyforia Narrator v1”** = candidata B din run 4: bază `Cillian_en-Irish_M_1`, `accents_en.british` 1.5, `texture.deep` 2, `identity.age` 0.6, `room.clean` 4, `emotions.serene` 4, `delivery.tempo` 3 (Pace maxim); ~2,8 cuvinte/s (~170/min). Fișierul-sursă: `voices/whyforia_narrator_v1.json`.
- **Cum se generează** (gratuit, CPU, Actions): `tts-lines.yml` → `scripts/tts_lines.py <lines.json> <out> voices/whyforia_narrator_v1.json`, cu pașii de pregătire scriși direct în workflow (Python 3.12, `zonos3-cli` + `spk-encoder-cli` compilate din `Zyphra/ZONOS3-Mini@77a3baf`, modelele GGUF în cache). Fiecare replică e verificată (durată, transcriere, fără vorbit peste text) și refăcută cu alt seed (3 încercări); raport în `report.md`. **Diferență față de Thomas:** producția folosește direct presetul (amprenta de bază + controale), nu doar o amprentă clonată, pentru că Calm și Pace sunt controale „ascunse” pe care o amprentă nu le poartă. Amprenta clonată din referință (`whyforia_narrator_v1_clone_embedding.npy`) e păstrată ca rezervă.
- `scripts/tts_lines.py` vechi (pachetul `ZONOS3-Mini-hf`, fără controale) a fost înlocuit.

### Istoricul alegerii

- Unealta: **Zyphra ZONOS3-Mini** (Apache-2.0), Voice Studio din Space-ul `huggingface.co/spaces/Zyphra/ZONOS3-Mini` (direct: `zyphra-zonos3-mini.hf.space`). În Voice Studio: **oprește „Auto”** (altfel randează și consumă cotă la fiecare mișcare de slider); sliderele au scări diferite; pentru un accent, pornește de la o voce de bază cu acel accent.
- Candidate respinse (prea vesele): `siphon-core/voices/explainer/` — `v1_wyatt_warm.wav` (Wyatt en American M 1), `v2_jett_young.wav`, `v3_savannah_warm.wav`, cu setările în `README.md` de acolo.
- **Ținta (schimbată 7 dec 2026): bărbat britanic, matur, calm, de documentar, diferit de Thomas** (deci nu baza Rupert en British M 1 cu setările din 8.1; altă voce de bază britanică sau alt registru: vârstă, înălțime, ritm).
- **Unelte comparate pe 7 dec 2026** (licențe verificate pe model card / raport tehnic):
  - **ZONOS3-Mini** (Apache-2.0) — recomandat: control numeric (vârstă, accent, textură, ritm, emoție), 27 de voci implicite, clonare dintr-o referință → amprentă 192-d folosită deja de `scripts/tts_lines.py` pe CPU. Voice Studio rulează și **în browser prin WebGPU, pe GPU-ul calculatorului, fără server**: `https://zyphra.com/zonos3-mini/localplayground#cast` (varianta simplă: `/localplayground/lite`) → nu consumă cota ZeroGPU. De verificat la prima folosire că merge pe Mac-ul proprietarului.
  - **Qwen3-TTS 1.7B VoiceDesign** (Apache-2.0): vocea se descrie în text („a British man…”), 10 limbi. Risc: descrierea în text e mai puțin controlabilă (lecția Ming de pe canalul-frate: oscilează între extreme), rulează pe GPU (cotă), iar pipeline-ul nostru de CPU nu e făcut pentru el.
  - **Chatterbox** (MIT) și **Step-Audio-EditX** (Apache-2.0): clonează dintr-o referință, nu creează o voce nouă de la zero → utile doar ca rezervă, după ce există o referință.
  - Excluse (necomerciale): Breeze TTS 2, Fish Audio S2 Pro, Higgs Audio V3, Voxtral TTS.
- **Unealta aleasă (proprietarul, 7 dec 2026, 11:29): ZONOS3-Mini, Voice Studio în browser prin WebGPU.** Verificat pe Mac-ul proprietarului, în Chrome: merge („In this browser”), la prima deschidere descarcă ~920 MB (model + codec), apoi randează local, **fără cotă Hugging Face**; „Auto” poate rămâne pornit aici (nu costă nimic).
- Voci englezești de bază în studio: Cillian (Irish M), Imogen (British F), Jett (energetic M), Morgana (witch F), **Rupert (British M, baza lui Thomas)**, Sakura (anime F), Savannah (American F), **Thaddeus (announcervoice M)**, Willow (asmr F), Wyatt (American M). Singurul bărbat britanic nativ e Rupert.
- **3 candidate pregătite și salvate la „Your voices” în browserul proprietarului** (același text de test, de ascultat și ales de el; Claude nu le poate auzi):

  | Nume în studio | Bază | Accent | Vârstă | Restul |
  |---|---|---|---|---|
  | `Whyforia A - Thaddeus England 52` | Thaddeus en announcervoice M 1 | England 1.50 (starting point „BBC newsreader”) | ~52 | textură spre Authority, Room +5.7, Calm ×4, restul implicit |
  | `Whyforia B - Cillian England 47` | Cillian en Irish M 1 | England 1.50 („BBC newsreader”) | ~48 | la fel |
  | `Whyforia C - Rupert British 60` | Rupert en British M 1 | home (britanicul lui propriu) | ~60 | Room +5.7, Calm ×4, Pace implicit (Thomas are ~44 de ani și Pace maxim) |

  Text de test: „Every night, your brain does something strange. It switches off the world, locks your body in place, and starts telling you stories. Some of them you forget by breakfast. Others stay with you for years. So what is actually going on in there? Let's start at the very beginning.”
- **Problemă (7 dec 2026, 11:53): studioul din browser nu dă audio folosibil pe Mac-ul proprietarului.** Proprietarul nu a auzit nimic. Măsurat din pagină: textul de ~17 s a ieșit în 6,1 s, o frază de ~9 s în 1,5 s (cu forma de undă aproape plată), iar mai devreme o randare a ieșit de 100 s; după reîncărcarea paginii, la fel. În plus, „Save to Your voices” păstrează doar vocea de bază și vârsta: la candidata A accentul a revenit pe „no accent”, Room pe 0. **Cele 3 candidate din tabelul de mai jos NU sunt valide** (nu au fost ascultate de nimeni). Lecție: nu se raportează o voce ca „gata” fără fișierul audio verificat (durată plauzibilă) și trimis proprietarului. Controlul din automatizare merge prin evenimente de tastatură trimise direct elementelor `[role=slider]` (săgeți), nu prin tras cu mouse-ul.
- **Soluția care merge (7 dec 2026, seara): `voice-design.yml`, gratuit, pe CPU în Actions.** Compilează CLI-ul oficial `zonos3-cli` (C++/ggml, `Zyphra/ZONOS3-Mini` fixat la `77a3baf`, cu submodulele `servers/ggml/ggml` + `third_party/zyphra-textnorm`; build ~5 min, apoi din cache), descarcă `gguf/backbone-ptq.gguf`, `zac-keep2.gguf`, `steer.gguf` (public, fără token, ~1,1 GB, în cache) și randează candidatele din `voices/design/candidates.json` cu amprenta vocii de bază (`assets/default_voices/English/<nume>.embedding.npy`) și controalele din studio ca `--control set.direcție=doză` (tabelul de corespondență: `voices/design/README.md`). Fiecare variantă e verificată automat (durată + transcriere faster-whisper `small.en` + „vorbit peste text”) și reîncercată cu alt seed. ~15 s de CPU per variantă. Capcane: `--tts` nu acceptă `--language`; faster-whisper pe Python 3.14 cade la PyAV → Python 3.12 și audio dat ca array de 16 kHz.
- **Run 3 (7 dec 2026, 18:52): 4 candidate trimise proprietarului** (`voice-tests:voice-design/run-3/`): A Thaddeus + England 1.5 + autoritate 3 + vârstă +1 (28,7 s, 100% cuvinte), B Cillian + England 1.5 + deep 2 + vârstă +0,6 (25,0 s, 100%), C Rupert + vârstă +1,8 + deep 2 + pitch −0,5 + tempo −0,5 (24,1 s, 100%), D Wyatt + England 1.5 + autoritate 2 + vârstă +1 (29,4 s, 90%: ultima frază nu se aude clar). Toate cu room.clean 4 și emotions.serene 4 (Calm). Toate sunt mai lente decât ritmul-țintă (~19 s pentru text) → la vocea aleasă se reglează ritmul (`delivery.tempo` sau `--speaking-rate`). **Aștept alegerea proprietarului.**
- **Run 4 (7 dec 2026, 20:49): Pace la maxim (`delivery.tempo` 3) la toate, cerut de proprietar.** Durate pentru textul de test (49 de cuvinte): A 18,1 s, B 17,3 s, C 12,3 s (~240 cuvinte/min, foarte rapid), D 17,3 s; toate cu 100% din cuvinte auzite. Trimise proprietarului (`voice-tests:voice-design/run-4/`). **Aștept alegerea lui.**
- Capcane în studio: pinul de pe harta de accente nu se lasă tras fiabil din automatizare (rămâne în Irlanda/Țara Galilor sau în mare) → pentru accent englezesc se apasă starting point-ul **„BBC newsreader”** (pune England 1.50 + Authority + Room +2.0 și șterge mutările de dinainte, deci se apasă primul); schimbarea vocii de bază șterge și ea mutările; butonul „Calm” duce direct la ×4.
- După alegere: fișierul de referință în `whyforia-core/voices/`, amprenta `.pt`, apoi totul pe CPU în GitHub Actions ($0).

## 6. Ce există deja și se refolosește direct (din ep. 010 Siphon Files, „The Wrong Number”)

Ep. 010 a fost făcut exact în stilul dorit pentru Whyforia: desen animat 2D plat, marionete desenate în cod, culori vii, nimic static peste 1 s, fără imagini AI, doar voce. E **modelul de producție** pentru Whyforia. Publicat ca `KmxzSRiAUmo` (programat 10 dec 2026).

- **`siphon-ep010/graphics/motion/toon.py`** — kitul „toon” (≈1.500 de linii, Cairo): paletă vie (INK #1B1A2E, CREAM #FFF6E5, CORAL, YELLOW #FFD23F, MINT #3DDC97, BLUE #3A86FF…), `class Puppet` (mai multe personaje dintr-un singur schelet: formă de cap, păr, haine, accesorii; brațele trec în fața capului când mâna e ridicată; recuzită în mână; mers, clipit, respirație, vorbit procedurale), `class Track` (chei de animație cu anticipare și depășire `inout_back`, decalaj între părți: mâna stângă 0,05 s, dreapta 0,07 s, capul 0,10 s, privirea 0,04 s), `camera()` cu legănare, `caption()`, `source()`, fundaluri mereu în mișcare (`sky`, `clouds`, `hills`, `sun`, `stars`, `confetti`, `wallpaper`, `window`, `city`), recuzită (`phone` cu `chat_screen`, `laptop` cu `trade_screen`, `sofa`, `lamp`, `dog`, `shop`, `house`, `car`, `plane`, `palm`, `coin`, `bill`, `arrow`, `stamp`, `big_number`).
- **`siphon-ep010/graphics/motion/scenes_pb1.py`, `scenes_pb2.py`** — 91 de scene unice + 8 cartoane de capitol; **`ep010.py`** — montajul, cu `check()` care oprește randarea la scene sub 1 s, goluri, suprapuneri, design-uri repetate.
- **`siphon-ep010/graphics/motion/engine.py`** — motorul (pycairo + ffmpeg), temele (`SIPHON_THEME`, aici `ep010pb`; `backdrop_toon`), `render()` pe segmente de 10 s în paralel, `still()`.
- **`siphon-core/graphics/puppet/`** — prima marionetă refolosibilă: `puppet.py` (personaj din JSON, `characters/round_orange.json`), `physics.py` (Pymunk, MIT: obiecte care cad și ricoșează din personaj), `demo_coins.py`, workflow `puppet-demo.yml`. `toon.py` e versiunea 2, mai bună.
- **Personajul B** (ales pentru varianta cuantică, apoi abandonată): cap perfect rotund, piele portocaliu-cald, ochi ovali albi mari, sprâncene groase, gură largă, fără păr, pulover bleumarin, brațe și picioare negre „de cauciuc”: `siphon-ep010/illustrations/ep010/characters/char_B_round_orange.png` și `_archive_quantum/`. Poate fi punct de plecare pentru mascota Whyforia (de confirmat cu proprietarul).
- **3D de probă** (Blender 4.2 headless pe Actions, ~1 s/cadru 1080p pe CPU): `siphon-ep010/blender/ep010/` (`toon3d.py`, `cast.py`, `ben_common.py`, `scene_c5.py`), workflow `blender.yml`, gura cu Rhubarb Lip Sync (`rhubarb.yml`). Concluzie: corp din piese rigide, mișcare scrisă din cod; direcția recomandată a rămas **2D îmbunătățit**.
- **Varianta cuantică arhivată** (39 de ilustrații Z-Image în stil desen plat, ~30 de grafice explicative: monedă care se învârte, biți, unde, termometru, qubiți): `siphon-ep010/_archive_quantum/` și `HANDOFF-ep010.md`. Bun model pentru un episod „How it works”.

### Reguli de animație învățate (obligatorii)
- **Coatele doar în față** (nicio „mână ruptă”); **fiecare tăietură = desen nou**, niciodată același desen cu zoom (10 dec 2026).
- **Picioarele nu alunecă**: mersul e condus de distanța parcursă (`stride=`), nu de ceas; recuzita se ține în mână; nimic peste fețe; textul încape în chenar; capetele nu sunt tăiate; niciun ecran gol (9 dec 2026, `PIPELINE-episod-nou.md` 6b).
- **Fără oameni giganți lângă alți oameni** în aceeași scenă: aceeași mărime pentru toți; prim-planul e cadru separat (10 dec 2026, `audit_frames.py` → „SCALE”).
- **Orice obiect care se deplasează are fața în sensul mișcării** (mașină, câine, avion, personaj); dacă se întoarce, se întoarce și desenul.
- Nimic static peste 1 s; fundalurile se mișcă mereu.
- Subtitrările de pe ecran și eticheta de sursă stau **în afara** mișcării de cameră.
- Thumbnail-urile se desenează **din cod, cu marionetele episodului**; fundalurile Z-Image pentru thumbnail au fost respinse.
- Orice desen cu `arc()` pornește cu `ctx.new_path()` (altfel apare o linie rătăcită din „current point”-ul textului).
- `pop()` nu are voie să dea scară 0.
- **Fredoka** (fontul de desen animat, OFL) nu are glifele ≈ ≤ → — ₿ și cifre superscript: folosește „~”, „UP TO”, „vs”, „·”. Se descarcă în runner cu curl din `google/fonts`; e și în `siphon-ep010/fonts/Fredoka.ttf`.
- În sesiunea Claude nu există pycairo: structura se testează cu un modul `cairo.py` fals (`PYTHONPATH=/tmp/fake`), iar imaginea reală doar prin workflow cu `stills="t1 t2 …"`.

---

# PARTEA B — SIPHON FILES (tot ce se știe, ca sursă de inspirație)

## 7. Canalul și repo-urile

**Siphon Files** — canal YouTube în engleză, documentar/investigație despre escrocherii, furturi și fraude („where the money went”); din 6 dec 2026 crypto e doar unul dintre subiecte. Prezentator: **Thomas Archer**, personaj AI inventat (față + voce sintetice), britanic, ~44 de ani. Canal `@siphonfiles`, Channel ID `UC_w7oZaLq8wq3absfPkBu2g`, brand account separat, creat 20 nov 2026. Playlist `PLEnuhe2RTLmg` („Scams & Heists, Investigated | Siphon Files”).

Organizația GitHub **`siphonfiles`**. O sesiune nouă atașează repo-urile cu unealta `add_repo` (aplicația Claude e instalată pe organizație), apoi le clonează.

| Repo | Ce conține |
|---|---|
| `siphonfiles/siphon-core` | uneltele comune: `graphics/motion/` (engine, scenes), `graphics/puppet/`, `presenter/` (portret, referințe, voce, amprentă), `voices/explainer/`, `sound/`, `scripts/`, `brand/`, `fonts/`, `kaggle/`, `research/`, `.github/workflows/`, **`CLAUDE.md`** (regulile generale + jurnalul complet de decizii), **`PIPELINE-episod-nou.md`** (procesul pas cu pas, 16 secțiuni), `HANDOFF-ep001.md`, `HANDOFF-ep003-coldcard.md`, `REVIEW.md`, `README.md` |
| `siphon-ep001` | Drift — publicat 23 nov 2026, `kOfkyFjkzPY`; conține și pachetul DaVinci Resolve |
| `siphon-ep002` | Bitget — publicat 28 nov 2026, `3XH8W7ur_dc` (linkul nu se accesează, doar se citează); aici e garda `check_no_flash` |
| `siphon-ep003` | Coldcard — publicat 4 dec 2026, `TL-x-ZXQwsc`; `scripts/screen_content.py` |
| `siphon-ep004` | Ledger (implantul) — `SHmu_b3oLVw`, programat 14 dec 2026, 18:00; registrul cotei HF `quota/hf_ledger.md` |
| `siphon-ep005` | crash-ul din 10 oct 2025 — `cVjHi7edHbQ`, programat 21 dec 2026, 18:00 |
| `siphon-ep006` | spaima AI-criptografie / Bitcoin $41K — publicat 5 dec 2026, `pm1Y1YxTjHs`; Short `zWd6P2elUkM`; primul pipeline Blender |
| `siphon-ep007` | vânzătorii forțați — `bbvpjuFLMSA`, programat 7 dec 2026, 18:00; fără Thomas |
| `siphon-ep008` | „Billions Stolen. Bitcoin Never Broke.” — **în producție**, cu Thomas (15 clipuri 720p, 3 pe zi din cota gratuită: 6 dec i1–i3 făcute; 7 dec a11, a12, b10; 8 dec c6, d1, d7; 9 dec e1, e4, e11; 10 dec f1, f7, g8) + 9 scene Blender |
| `siphon-ep009` | nu am informații în sesiunea asta |
| `siphon-ep010` | „The Wrong Number” (pig butchering), desen animat 2D — `KmxzSRiAUmo`, programat 10 dec 2026, 18:00; **modelul pentru Whyforia** |

Fiecare repo de episod are în `CLAUDE.md` secțiunea 0 (deciziile episodului) + copia regulilor generale. Branch-uri: `main` (cod), `renders` (sunet final, cadre, rapoarte, ilustrații generate), `voice-tests` (vocile). Randările finale sunt în **Releases** (`epNNN-render-N`).

## 8. Tehnologii și arhitectură

Principiu: **nimic nu depinde de calculatorul proprietarului; cost de rulare aproape zero.** Tot ce se poate face pe CPU rulează în **GitHub Actions** (workflow-uri doar `workflow_dispatch`/`push`, niciodată `pull_request`). GPU doar pe Hugging Face ZeroGPU (cota PRO a proprietarului, 40 min/zi), și doar pentru ce intră efectiv în episod.

### 8.1 Vocea
- **ZONOS3-Mini** pe CPU în Actions (`tts-lines.yml` + `scripts/tts_lines.py`), factor de timp real ~0,9; un episod de 10 min ≈ 10 min de CPU, $0. Vocea vine din amprenta clonată (`embed_speaker`, vector 192-d); pachetul `Zyphra/ZONOS3-Mini-hf` nu are controalele de „steering” din Voice Studio; viteza se reglează cu `speaking_rate`.
- Vocea lui Thomas („Siphon Narrator v1”), ca model de setări în Voice Studio: bază Rupert en British M 1; ~44 ani; Pitch -0.5; Intonation +0.4; Room +5.9; Pace maxim; Read↔chatty +0.7; Liveliness +1.0; Mood Calm ×4. Măsurat: ~96 Hz, ~196 cuvinte/min.
- Scris pentru ureche: propoziții scurte, contracții; cifre, date, tickere scrise în cuvinte. Replicile sunt într-un JSON (`sound/epNNN/epNNN_lines.json`), generate pe părți în paralel.
- **Capcane ZONOS:** o replică terminată în „—” sau „…” își pierde ultimul cuvânt → se generează cu punct. Nume greșite frecvent („Siphon” → „Cifen”, „Bitget”, „qubits” → „core bits”, „CISA”): seed-uri noi, scriere pe silabe („cue-bits”), sau reformulare. La lipituri de cuvinte: ia fraza întreagă din aceeași replică și taie în liniște.
- **Verificare:** LanguageTool en-GB (`scripts/lt_check.py`, `lt-check.yml`, Java 17; `language_tool_python` 3.x a redenumit `errorLength`/`ruleId` în `error_length`/`rule_id`) pe replici și pe toate textele de pe ecran; **ASR pe mixul final cu două modele** (faster-whisper `large-v3` și `medium.en`; `scripts/cut_mix_lines.py`, `asr-mix.yml`). Problemă reală = ambele aud același cuvânt greșit sau un nume e greșit; omofonele și cifrele scrise altfel nu contează.

### 8.2 Sunetul (totul sintetizat în cod, $0)
- `sound/episode_mix.py` (planul pe episod, stems, master **-14 LUFS**, vârf ≤ -1,5 dBTP; scrie `*.timeline.json`, pe care se sincronizează grafica), `sound/heist_design.py`, `heist_tracks.py` (piese proprii: `vault_run`, `memory_piano`, `spy_wire`, **`curious_pluck`** = marimba + pizzicato, 100 BPM, făcută pentru explicații animate), `sting_design.py`, `teaser_mix.py`, `sfx_layer.py` (whoosh, pop, tastatură, notificare).
- Reguli: muzica doar în teaser și în momentele-cheie, nu fundal continuu; intră lin (~3 s) și iese lin (~4–5 s), niciodată tăiată; sub explicații la ~-17 dB; lovituri de bas pe tăieturile din teaser. Varianta ambientală a fost respinsă („sună a înmormântare”).
- Stable Audio Open Small pe CPU pentru efecte (`sfx-gen.yml`): salvează cu `soundfile`, taie `sample_size` la lungimea efectului.

### 8.3 Grafica din cod
- **Motor propriu Python + Cairo + ffmpeg** (`graphics/motion/engine.py`), ales în locul HyperFrames/Remotion: merge fără Chrome și fără internet. Scenele sunt funcții `(ctx, t, d)` puse pe cronologia sunetului; randare pe segmente de 10 s per nucleu, H.264 10-bit, BT.709; fundal niciodată aproape negru (face benzi la compresie).
- Fiecare episod are tema lui (`SIPHON_THEME=epNNN`: culoare de fundal, un accent, motiv de fundal, 3 fonturi OFL) și fișierele `epNNN.py` + `scenes_epNNN.py`.
- Stilul „documentar ilustrat” (Siphon Files clasic): ilustrații **Z-Image-Turbo** (2048x1152, 8 pași, ~13 s de cotă/imagine) animate pe CPU cu **parallax 2.5D** din hartă de adâncime (**Depth Anything V2 Small**, `depth-maps.yml`), ceață, raze, lumini care pâlpâie, ninsoare (`scenes.py`, scena `illus`). Pentru Whyforia contează mai puțin; se folosește kitul `toon.py`.
- **Blender 4.2 headless** pe Actions pentru scene 3D (`blender.yml`, `blender/lib.py`), gratis.

### 8.4 Thomas pe ecran (nu se aplică la Whyforia, dar e bine de știut)
- **LongCat-Video-Avatar 1.6** (MIT) prin Space-ul public `victor/LongCat-Video-Avatar-1.6`, din Actions (`longcat-batch.yml`, `scripts/longcat_clip.py`, `gradio_client` cu `token=`). Doar 720p, „DBCache faster”; un clip de 5 s ≈ 10,7 min de cotă ≈ $1,07 dacă e plătit; limită de 240 s GPU pe cerere. Ținută nouă la fiecare episod (Z-Image + Qwen-Image-Edit-2511). Thomas apare doar în video, niciodată ca poză.
- Kaggle (GPU gratuit): LongCat nu merge pe T4; LivePortrait e oprit de Kaggle; au mers LatentSync 1.5 (resincronizare de buze) și Real-ESRGAN.

### 8.5 Randarea și livrarea
- `render-epNNN.yml`: `scale=1` → 1080p + previzualizare 720p; `scale=2` → 4K; `stills="10 95 300"` → doar cadre pe branch-ul `renders`. Joburi CPU în paralel → concat + sunet → **Release** `epNNN-render-N`. O sesiune Claude nu poate crea Release-uri sau tag-uri (403); workflow-ul poate. Release-ul se citește cu `gh api repos/<org>/<repo>/releases/tags/<tag>`.
- Pe repo **privat** minutele Actions se numără (2.000/lună pe organizație); pe repo **public** runner-ele standard sunt gratuite, dar tot conținutul e vizibil: niciodată secrete sau date personale în fișiere ori loguri. `whyforia/whyforia-core` și `whyforia/whyforia-ep001` sunt **publice** (verificat 7 dec 2026).
- Media mare nu intră în git: Release-uri sau branch-ul `renders`.
- 4K doar cu acordul proprietarului. Videoul mare îl alege proprietarul în fereastra de upload (extensia Chrome urcă fișiere de maximum 3,8 MB, din directorul sesiunii).

### 8.6 Subtitrări și traduceri
- EN din cronologia vocii: `scripts/make_captions_ep010.py` → `episodes/publish/010-captions-en.srt`.
- 14 limbi (ro, es, pt-BR, de, fr, it, pl, tr, ru, id, vi, hi, ja, ko): un fișier `<limbă>.txt` cu o linie per replică → `scripts/build_captions_ep010.py` → `.srt` (verifică număr de linii, cifre, nume, caractere/secundă). Titluri traduse în `episodes/publish/010-titles.md`. Traducerile nu sunt verificate de vorbitori nativi.

## 9. YouTube Studio (cum se lucrează din Chrome)

- Setări la fiecare upload: titlu, descriere cu capitole și surse, tag-uri, thumbnail, playlist, **„AI use = Yes”** (altered or synthetic content), fără promovare plătită, nu e pentru copii, limba English (UK la Siphon; pentru Whyforia probabil English US), categoria Education, locuri și concepte automate oprite, ecran de final (subscribe + „Best for viewer”), subtitrarea EN din fișierul nostru (draftul din Studio e cel automat: se înlocuiește), apoi limbile.
- **Fluxul de limbi:** Languages › Add language › alegi limba (lista nu se filtrează prin tastare; se dă click pe elementul `tp-yt-paper-item` din DOM) › titlu › Manual subtitles „Add” › Save changes › Upload file › „With timing” (input de fișier ascuns, găsit cu `find`) › Publish.
- Escape în asistentul de upload închide dialogul (rămâne draft).
- Thumbnail propriu și programarea cer verificarea canalului prin telefon (o face proprietarul); linkurile din descriere care se pot accesa și Test & Compare cer „advanced features” (verificare video sau ~2 luni de istoric).
- Dublajul automat YouTube a fost abandonat (pistă germană prea rapidă).
- Competiția și cererea se măsoară din Chrome: pagina de căutare YouTube + `window.ytInitialData`; sugestiile de căutare: `fetch('https://suggestqueries-clients6.youtube.com/complete/search?client=youtube&ds=yt&q=…')` de pe o pagină youtube.com.

## 10. Lecții de piață de pe Siphon Files (de aplicat din prima la Whyforia)

- **Cerere totală ≠ cerere actuală (9 dec 2026):** subiectul are nevoie și de interes recent: viteza videourilor mari (citite de două ori, la ore/o zi distanță) + videouri din ultimele ~3 luni care strâng, inclusiv la canale mici/noi (cazul Malone Lam). Regula completă: secțiunea 2 și `PIPELINE-episod-nou.md`, pasul 1.
- **Concurență mică = cerere mică.** Primele subiecte (Drift, Bitget, Coldcard) au fost alese pentru concurența mică și au făcut zeci de vizualizări. Prag de cerere: subiectul intră în finală doar dacă 2–3 videouri de la canale diferite au peste 200k vizualizări pe el.
- **YouTube nu recomandă canalul**, deci videoul trebuie găsit din căutare: titlul se construiește din sugestiile de căutare, iar prima pagină pentru fiecare expresie se încadrează ca *blocată* (doar canale mari), *fără volum* (canale mici cu zeci de vizualizări) sau *câștigabilă* (canale mici cu vizualizări mari). Expresia căutată stă la începutul titlului, în primele rânduri ale descrierii, în capitole și e rostită în primele 30 s.
- Date reale (6 dec 2026): videoul de actualitate „Bitcoin Crash to $41K” a avut de 3× mai multe afișări decât orice episod și cea mai bună retenție (51%), dar CTR 1,7%: punctul slab e thumbnail-ul/titlul.
- **Titluri** (`title-psychology.md`): afirmație, nu întrebare (întrebările ≈ 0,82×); 5–8 cuvinte; un singur gol precis de curiozitate; un cuvânt de pierdere ajută; fără „this/these”; textul de pe thumbnail are 3–5 cuvinte și completează titlul, nu-l repetă.
- **Retenție** (`retention-psychology.md`, `suspense-storytelling.md`): primele 30 s confirmă exact titlul și thumbnail-ul; rezultatul la început, apoi „cum s-a ajuns aici”; un gol de informație mic per secțiune, închis mereu; relansare la 60–90 s; scene concrete; maximum 2–3 cifre rostite pe secțiune; „dar / așa că” între scene; un om de care să-ți pese; finalul revine la prima imagine; zero promisiuni neplătite.
- Durata: peste 8 minute (prag de mid-roll); la ep. 010, 8:45 a fost acceptat fără umplutură.
- Canalele mari de documentar (fern, Coffeezilla, Crumb): mărimea subiectului decide; un om în centru, în titlu; titluri fără jargon.

## 11. Procesul unui episod (din `siphon-core/PIPELINE-episod-nou.md`, adaptat pentru animație fără prezentator)

1. **Subiect**: research de cerere măsurat pe YouTube (pragul de mai sus) + titlul din căutare.
2. **Fișa de fapte** (`research/epNNN-facts.md`) cu surse numerotate S1…Sn; doar surse primare; unde faptul e în mișcare, replica spune „as of the date this video was made”.
3. **Scriptul** (`episodes/NNN-slug.md`), ~1.300–1.450 de cuvinte pentru 9–10 min, pe replici scurte cu id (a1, a2…); verificat cu LanguageTool; **nu așteaptă aprobarea proprietarului**.
4. **Vocea** pe CPU, ASR în buclă pe două modele, refaceri punctuale.
5. **Mixul** → `renders:audio/epNNN_audio.m4a` + cronologia `epNNN_full.timeline.json`.
6. **Grafica**: tema episodului, `scenes_*.py`, `epNNN.py` cu `check()`; fiecare scenă unică; cartonul apare exact pe cuvintele lui și stă cât se vorbește despre el.
7. **Randare 1080p** → verificare pe foi de contact, scenă cu scenă, cu corecturi în buclă fără aprobare (fără flash-uri sub 1 s, repetări, texte tăiate, glife lipsă, ecrane goale).
8. **Link 720p** din Release pentru telefon → titlu (3–5 propuneri, una recomandată) → thumbnail-uri din cod → descriere cu capitole și surse → subtitrări EN + 14 limbi.
9. **4K cu acord** → upload și programare în Studio.
10. **CLAUDE.md** la zi după fiecare pas, commit + push.

**Reguli de calitate, obligatorii la fiecare episod (8 dec 2026):** scenariul primește cel mai mult timp (draft + minimum două rescrieri); o metaforă vizuală pe idee, schițată înainte de cod (`plans/epNNN-visual.md`); 5–10 scene-cheie alese dinainte și lucrate mai atent decât restul; muzica se plasează după imaginea montată.

## 12. Ce s-a copiat în `whyforia-core` (făcut 7 dec 2026)

Unde a ajuns fiecare lucru din lista de mai jos:

| În `whyforia-core` | Ce e | Schimbat față de sursă |
|---|---|---|
| `graphics/motion/engine.py` | motorul | fără temele ep002–ep007, fără fundalurile lor, fără `siphon_mark` și fără vignetă; paleta implicită = hârtie crem de desen animat; `ACCENT` (cu `AMBER` ca alias); `WHY_SCALE`, `WHY_THEME` (gol = scenele pictează tot cadrul, `paper` = buline + monede), `WHY_HEAD` / `WHY_MONO` / `WHY_SERIF` |
| `graphics/motion/toon.py` | kitul toon | doar comentarii |
| `graphics/motion/_model_ep010/` | `scenes_pb1.py`, `scenes_pb2.py`, `ep010.py`, `ep010_full.timeline.json` | căile spre `../engine.py` și `../toon.py`; conținutul e al episodului-model (apare „SIPHON FILES” pe cartoane), nu se refolosește ca atare |
| `graphics/puppet/` | marioneta v1 + `puppet-demo.yml` | — |
| `scripts/` | `tts_lines.py`, `asr_check.py`, `cut_mix_lines.py`, `lt_check.py`, `make_captions_ep010.py`, `build_captions_ep010.py`, `sfx_gen.py` | `tts_lines.py` citește amprenta din `WHY_VOICE` (implicit `voices/whyforia_narrator_v1_embedding.pt`) și se oprește cu mesaj clar cât timp vocea nu există; `lt_check.py` ia limba din `LT_LANG` (implicit `en-US`) |
| `sound/` | `episode_mix.py`, `heist_design.py`, `heist_tracks.py`, `sfx_layer.py`, `sting_design.py` + dependențele lor `teaser_mix.py`, `underscore_design.py`; `_model_ep010/ep010_mix.py` | codul neschimbat (în `episode_mix.py` a rămas planul ep. 001 al canalului-frate ca exemplu; `sfx_layer.py` are o funcție legată de montajul acelui episod); de curățat când se scrie primul mix Whyforia |
| `.github/workflows/` | `tts-lines`, `asr-check`, `asr-mix`, `lt-check`, `render-episode` (fost `render-ep010`), `thumbs-episode` (fost `thumbs-ep010`), `blender`, `rhubarb`, `sfx-gen`, `fetch-font`, `puppet-demo` + **`model-stills`** (nou) | episodul e parametru (`ep=ep001`), nu mai e scris în fișier; fișierele de ieșire se numesc `whyforia_<ep>_…`; toate doar `workflow_dispatch` |
| `thumbnails/_model_ep010/make_ep010_v3.py` | model de thumbnail din cod | căile; scrie în `thumbnails/_model_ep010/out/` |
| `fonts/` | `Fredoka.ttf`, `Fredoka-OFL.txt` | — |
| `brand/_model_siphon/make_banner.py` | model de banner cu zona sigură | neschimbat (are căi și titlu Siphon; e doar de citit) |
| `research/` | cele 6 fișiere | — |
| `voices/explainer/` | README + cele 3 candidate respinse | — |
| `PIPELINE-episod-nou.md` | procesul unui episod | rescris pentru Whyforia |

Necopiate intenționat: orice ține de Thomas (portret, referințe, voce, amprentă, LongCat), scripturile și replicile episoadelor, brandul Siphon, registrul de cotă HF, Kaggle.

Verificat în sesiune: toate fișierele Python se compilează; modelul se construiește cu `cairo` fals (`ep010.py … --list`: 99 de scene, fără goluri/repetări); modulele de sunet se importă; workflow-urile sunt YAML valid. Imaginea reală: `model-stills.yml`, run 1 reușit (7 dec 2026): 6 cadre 1080p pe `renders:stills/model-run-1/` (t = 12, 95, 180, 300, 420, 500 s), verificate: Fredoka se încarcă, culorile kitului sunt cele vii, fără vignetă, marionete, recuzită, fundaluri și text întregi. Motorul curățat randează corect.

### Lista de pornire (cum era în predare)

| Din | Ce | Observații |
|---|---|---|
| `siphon-ep010/graphics/motion/` | `engine.py`, `toon.py`; `scenes_pb1.py`, `scenes_pb2.py`, `ep010.py` ca model în `_model_ep010/` | redenumește variabilele `SIPHON_*` în `WHY_*`; scoate temele și marca Siphon din engine (`siphon_mark`) |
| `siphon-core/graphics/puppet/` | tot | opțional, `toon.py` îl înlocuiește |
| `siphon-ep010/scripts/` | `tts_lines.py`, `asr_check.py`, `cut_mix_lines.py`, `lt_check.py`, `make_captions_ep010.py`, `build_captions_ep010.py`, `sfx_gen.py` | |
| `siphon-ep010/sound/` | `episode_mix.py`, `heist_design.py`, `heist_tracks.py` (pentru `curious_pluck`), `sfx_layer.py`, `sting_design.py`, `ep010/ep010_mix.py` ca model | fără piesele-semnătură Siphon ca identitate; Whyforia își face semnătura ei |
| `siphon-ep010/.github/workflows/` | `tts-lines.yml`, `asr-check.yml`, `asr-mix.yml`, `lt-check.yml`, `render-ep010.yml`, `thumbs-ep010.yml`, `blender.yml`, `rhubarb.yml`, `sfx-gen.yml`, `fetch-font.yml` | pe fiecare repo se pun secretele necesare (`HF_TOKEN` doar dacă se folosește HF); secretele de organizație nu merg pe repo-uri private pe planul gratuit |
| `siphon-ep010/thumbnails/` | `make_ep010_v3.py` ca model | |
| `siphon-ep010/fonts/` | `Fredoka.ttf` + licența OFL | |
| `siphon-core/brand/` | `make_banner.py` ca model | brand nou, fără marca Siphon |
| `siphon-core/research/` | `second-channel-research-2026-12.md`, `fast-growing-channels-2026-11.md`, `title-psychology.md`, `retention-psychology.md`, `suspense-storytelling.md`, `documentary-channels-2026-12.md` | |
| `siphon-core/voices/explainer/` | README + cele 3 candidate respinse | doar ca istoric |
| `siphon-core/PIPELINE-episod-nou.md` | de rescris pentru Whyforia (fără Thomas, fără calendarul HF) | |

## 13. Licențe (doar uz comercial permis; verifică înainte de orice model nou)

Permise: Z-Image-Turbo, FLUX.1-schnell, Qwen-Image v1, Qwen-Image-Edit-2511 (Apache-2.0); ZONOS3-Mini, Qwen3-TTS, Step-Audio-EditX (Apache-2.0); Ming-3.0-tts, Chatterbox (MIT); LongCat-Video-Avatar 1.6, LivePortrait (MIT); Wan 2.2 (Apache-2.0); LatentSync (cod Apache, greutăți OpenRAIL++); Depth Anything V2 **Small** (Apache-2.0); Real-ESRGAN (BSD-3); Pymunk, Rhubarb Lip Sync (MIT); Blender (GPL, rezultatele sunt ale noastre); Fredoka și celelalte fonturi (OFL); Stable Audio Open (gratuit comercial sub $1M venit); LTX-2.x (sub $10M); ACE-Step 1.5 (MIT).
Excluse: FLUX.1-dev, Qwen-Image-2.1, MiniMax-H3-Image, NanoAvatar, Fish Audio, Higgs Audio V3, Voxtral TTS, F5-TTS, Phonon 40M, InsightFace (modelele), Depth Anything Base/Large.

## 14. Reguli de lucru cu proprietarul (valabile și la Whyforia)

1. Răspunsuri **doar în română**; conținutul canalului în engleză.
2. **Automatizarea merge cap-coadă fără să aștepte aprobări** (repo, script, verificări, corecturi). Se întreabă doar deciziile care sunt ale lui: numele, vocea, direcția, titlul și thumbnail-ul final, 4K, orice cost.
3. **Fără teste care consumă cotă sau bani** (Hugging Face ZeroGPU, Kaggle GPU, servicii plătite): se generează doar ce intră în episod și doar cu acordul lui; nimic din creditele HF fără „da” dat înainte. Probele se fac pe CPU.
4. **Task-urile lungi rulează în fundal**: pornești workflow-ul, răspunzi imediat, verifici la mesajul următor sau cu o verificare programată; niciodată buclă de așteptare în chat.
5. **Research de piață: măsoară, nu presupune.** Înainte de „nișă liberă” verifică cine e acolo și cu ce cifre; recomandări puține și verificate. Nu-i da liste „de confirmat”: confirmă singur.
6. **Fără date personale ale proprietarului în repo-uri** (nume, emailuri, conturi personale, căi de pe calculatorul lui) și **fără secrete** în fișiere sau loguri (doar GitHub Secrets). Claude nu introduce parole sau coduri; proprietarul se loghează singur.
7. Nu clona și nu imita voci sau fețe de persoane reale; fără logo-uri reale; fără clipuri din materialul altora.
8. Conformitate YouTube: conținutul AI e declarat, zero sfaturi de investiții, fiecare afirmație cu sursă.
9. Fiecare episod are repo-ul lui; uneltele comune stau în `-core`.
10. Ține acest fișier la zi și fă commit după fiecare decizie.

## 15. Unelte ale sesiunii Claude (ce a mers)

- **GitHub**: `add_repo` (cu push) + `git clone --depth 1` + `register_repo_root`; `gh api` merge doar pe repo-urile atașate (nu pe `orgs/…`); workflow-urile se pornesc cu `gh workflow run` / `gh api …/dispatches` și se urmăresc cu `gh api repos/<org>/<repo>/actions/runs`.
- **Chrome cu extensia Claude** (YouTube Studio, GitHub, Hugging Face): `browser_batch` nu trece de pe un site pe altul într-un singur apel; `file_upload` se apelează singur și acceptă doar fișiere din directorul sesiunii, sub 3,8 MB; paginile de setări ale aplicației Claude nu pot fi atinse.
- **Calculatorul proprietarului** (Mac M5, 16 GB) prin aplicația desktop: `device_bash` ține maximum ~170 s pe comandă, fără apeluri paralele; nu e nevoie de el pentru producție.
- **Verificări programate**: `send_later` (în aceeași sesiune). Atenție: sesiunea veche are programată pentru 7 dec 2026, 14:15, ziua 2 de clipuri Thomas la ep. 008 (`longcat-batch` în `siphon-ep008`); acea sarcină ține de Siphon Files, nu de Whyforia.
- Shell-ul sesiunii nu are acces la Hugging Face (lucrul cu HF se face din Actions cu `HF_TOKEN` sau din Chrome).

## 16. Jurnal de decizii Whyforia

| Data | Decizie |
|---|---|
| 2026-12-06 | Nume: Whyforia. Voce: narator american calm, matur (40+), aleasă de proprietar în Voice Studio (în curs) |
| 2026-12-07 | Pornim canalul. Organizația GitHub `whyforia` cu `whyforia-core` și `whyforia-ep001`; aplicația Claude instalată |
| 2026-12-07 | Document de predare scris (acest fișier) |
| 2026-12-07 | Vocea: accent **britanic** (nu american), bărbat matur, calm, diferit de Thomas; unealta în curs de ales (recomandare: ZONOS3-Mini, Voice Studio în browser prin WebGPU) |
| 2026-12-07 | Vocea aleasă: **B** (Cillian + England 1.5 + deep 2 + vârstă +0,6 + studio + Calm + Pace maxim), generată gratuit pe CPU cu CLI-ul oficial ZONOS3 (`voices/whyforia_narrator_v1.json`) |
| 2026-12-08 | Titlul ep. 001 ales: „AI 2027: The Prediction They Couldn't Take Back”; thumbnail-ul cu calendar + ochi respins, idei noi în discuție |
| 2026-12-07 | Fără mascotă: fiecare episod are personajele lui. Ep. 001 planificat pe AI 2027 (`plans/ep001-ai2027-plan.md`), nepornit |
| 2026-12-08 | Canalul YouTube Whyforia creat de Claude (@whyforia, `UCgdApVzQvy1oKNw61mcGtkw`), cu brandul din `whyforia-ep001/brand/out`. Ep. 001 randat (`ep001-render-6`), verificat cadru cu cadru; 3 thumbnail-uri trimise proprietarului |
| 2026-12-08 | **Ep. 001 publicat:** „AI 2027: The Prediction They Couldn't Take Back”, https://youtu.be/p0fLOJFuXpw, thumbnail F, 14 limbi; canalul verificat prin telefon (intermediate features) |
| 2026-12-08 | **Reguli pentru toate episoadele (proprietarul, 21:37; din „How to Make a Kurzgesagt Video”):** (1) scenariul primește cel mai mult timp: draft + minimum două rescrieri, nu se trece la voce în aceeași trecere; (2) o metaforă vizuală pe idee, schițată în `plans/epNNN-visual.md` înainte de codul scenelor; (3) 5–10 scene-cheie alese dinainte și lucrate vizibil mai atent; (4) muzica se plasează după imaginea montată, puțină și discretă. Detalii în `PIPELINE-episod-nou.md` (3, 3b, 5, 6) |
| 2026-12-09 | **Ep. 002 produs peste noapte** (cererea proprietarului, 00:59–01:04, cu accept pentru orice pas): „Why Gen Z Stopped Dating” (titlu de lucru), în `whyforia/whyforia-ep002`. Fișă de fapte cu 22 de surse, script în 3 treceri (133 de replici, 10:05), kit nou `kit02` cu **personaje cu gură**, 181 de cadre ≤ 5 s, randare 1080p: Release `ep002-render-3`. Nepublicat: titlul și thumbnail-ul le alege proprietarul. Direcția „generații / de ce nu mai…” (model: Hawk Live Economics) e de confirmat ca direcție a canalului |
| 2026-12-09 | Unealtă nouă: **pycairo se instalează în sesiune** (`pip install --break-system-packages pycairo`, fonturile din repo în `~/.fonts`) → cadrele și foile de contact se randează local, fără workflow; randarea completă rămâne în Actions |
| 2026-12-09 | **Reguli de grafică și montaj (proprietarul, 11:19, după previzualizarea ep. 002):** picioarele legate de sol (fără „alergat în gol”), recuzita ținută în mână, nimic peste fețe, textul în chenar, capete netăiate, fără ecrane goale; verificare automată `scripts/audit_frames.py` + foi de contact înainte de fiecare randare. Detalii: `PIPELINE-episod-nou.md` 6b. Kitul `kit02.py` (ep. 002) le aplică |
| 2026-12-07 | Opțiunea 5 de direcție: „Predicții verificate”; candidat de subiect mare: AI 2027 |
| 2026-12-07 | `whyforia-core` populat din `siphon-ep010` + `siphon-core` (secțiunea 12); motor fără marca Siphon, variabile `WHY_*`; workflow-uri cu episodul ca parametru |
| 2026-12-09 | **Regulă nouă pentru research-ul de subiect (proprietarul, 9 dec 2026, 20:53): pe lângă cererea totală, subiectul intră în finală doar cu INTERES RECENT**, măsurat pe YouTube din Chrome (`ytInitialData` pe pagina de căutare) și trecut în `research/epNNN-topic.md`: (1) **viteza**: vizualizările videourilor mari pe temă se citesc de două ori, la câteva ore sau o zi distanță; dacă cresc doar cu zeci, tema e stinsă, oricât de mari ar fi totalurile; (2) **videourile din ultimele ~3 luni** pe aceeași temă/format: câte sunt și cât au strâns, separat canale mari vs. canale mici/noi; tema trece doar dacă și cele recente strâng (țintă: cel puțin un video recent peste ~100k, iar canalele mici/noi recente cu mii, nu zeci-sute); dacă doar canalele mari mai prind, iar cele mici rămân la 1–3k, tema pică pentru noi; (3) un video viral vechi nu dovedește cerere actuală. Motiv: la Siphon Files, Malone Lam (videouri de 5M, 3M, 2M) era stins: videourile mari creșteau cu zeci de vizualizări în câteva ore, cele noi ale canalelor mici rămâneau la 1–3k; respins înainte de producție. Detalii: `PIPELINE-episod-nou.md`, pasul 1 |
| 2026-12-09 | **Sfaturi de creștere de la marii creatori „YouTube despre YouTube”** (cererea proprietarului, 21:16): `research/youtube-growth-advice-2026-12.md` (Paddy Galloway, MrBeast, Film Booth, Colin and Samir, Jenny Hoyos, vidIQ, Kurzgesagt; abonați măsurați 9 dec). Aplicăm: (1) ideea + titlul + 2–3 schițe de thumbnail **înainte de script**, subiectul cade dacă nu are un thumbnail clar la mărimea de telefon; (2) cele 5 filtre de idee ale lui Paddy în `research/epNNN-topic.md`; (3) formate dovedite mutate pe subiectele noastre („cunoscut, dar neașteptat”); (4) thumbnail cu un punct focal (o față mare de personaj), 2–4 cuvinte, test A/B la fiecare video, refacere dacă CTR < ~4% la 48 h; (5) prima imagine = scena din thumbnail, harta episodului la 15–30 s, re-captare la jumătate, final scurt după ultima dezvăluire; (6) serii cu playlist propriu pentru spectatorii care revin; (7) bancă de idei `research/idea-bank.md`. Nu luăm: față pe cameră, colaborări, postare zilnică |
| 2026-12-09 | **Ep. 003 ales (proprietarul, 21:39): „Gen Z și munca în era AI”** (de ce tinerii nu-și mai găsesc primul job), după scanarea `research/topic-scan-2026-12-09.md` (model: Hawk Live Economics, 25k abonați, 2,0M + 1,8M în 1–2 luni). Repo `whyforia/whyforia-ep003`: `research/ep003-topic.md` (20 de titluri, 3 schițe de thumbnail). Confirmarea finală după citirea 2 (viteza) |
| 2026-12-09 | **Titlul final se alege odată cu thumbnail-ul, înainte de script** (proprietarul, 21:46): la etapa de subiect nu ajung doar 10–30 de titluri-candidat; se stabilesc împreună titlul final și thumbnail-ul ales (+ variantele pentru testul A/B), apoi se scrie scriptul. La ep. 003 titlul se alege din cele 20 din `ep003-topic.md` după fișa de fapte (ce rulează deja nu se oprește) |
| 2026-12-10 | **Citirea 2 (viteza), 00:35:** Gen Z și munca e vie (Hawk Live „Why Employers HATE Gen Z” +10,5k în 3 ore, ~3,4k/oră) → ep. 003 confirmat. Tot vii: „What happens if” (Timebound ~3,6k/oră), natalitatea, Fireship 2027; încetinite: Dead Internet, Versors 2030, AI bubble, Every Level mici (`research/topic-scan-2026-12-09.md`) |
| 2026-12-10 | **Reguli noi după previzualizarea ep. 003 (proprietarul, 00:51), pentru toate episoadele:** (1) coatele se îndoaie doar în față, niciodată „rupte” spre spate (kit: cot limitat la 0..2,7 rad; shrug/wave refăcute); (2) **fiecare tăietură e un desen nou**: interzis același desen reluat cu zoom/altă încadrare; o replică mai lungă de un cadru are al doilea desen propriu, iar `check()` oprește randarea la orice reframe; (3) textele/baloanele nu acoperă capetele nici în mers; `audit_frames.py` include baloanele. Detalii: `PIPELINE-episod-nou.md` 6b, punctele 9–12 |
| 2026-12-10 | **Vizibilitatea la upload (proprietarul, 11:51): de acum videourile se urcă direct ca unlisted sau public, niciodată privat** (privat ascunde videoul și cere pași în plus). La pasul Visibility din Studio se alege Unlisted, dacă proprietarul nu spune Public |
| 2026-12-10 | **Reguli din „Variety content on YouTube – Do this first” (YouTube Insider, Kyle Monahan + Rene Ritchie; proprietarul, 13:02: „ține cont de ele în toate videourile viitoare”):** (1) **ancora canalului / fraza-misiune:** „Whyforia explains the real *why* behind what your generation gets blamed for — and the future it's walking into. With data, not blame.” Fiecare subiect nou trebuie să intre sub ea; (2) **format de show recognoscibil:** seria „Why Gen Z… (It's Not X)” = mit → date → partea cinstită → concluzie; titlu în aceeași formă; (3) **personaje fixe:** Dan și Maya sunt personajele recurente ale seriei Gen Z (de la ep. 004); personajele secundare se schimbă; (4) **formula de script:** teză (mitul) → dovadă → dovadă → dovadă → răsturnare („the part nobody tells you”) → concluzie care revine la prima imagine; (5) **testul „100 de canale”:** la fiecare subiect, în `research/epNNN-topic.md`: „ar putea exista videoul ăsta pe alte 100 de canale?”; răspunsul trebuie să numească ce e doar al nostru (povestea animată cu personajele fixe, sursele verificate, partea cinstită); (6) **experimente cu o singură variabilă** pe episod (de ex. doar thumbnail-ul în test A/B), cu metrica fixată dinainte (CTR la 48 h); (7) fila **Audience** din Studio („ce mai urmărește publicul tău”) se citește la research-ul de subiect, când există destule date |
| 2026-12-10 | **Regulă nouă de grafică (proprietarul, 16:40, după previzualizarea ep. 004):** fără oameni giganți față de alți oameni din aceeași scenă (ex. agentul imobiliar mare lângă Dan și Maya mici, ep. 004 la 3:05); toți oamenii dintr-o scenă au aceeași mărime. `scripts/audit_frames.py` semnalează „SCALE” (capete care diferă cu peste 30%). Detalii: `PIPELINE-episod-nou.md` 6b, punctul 13 |
| 2026-12-10 | **Reguli din analiza Kurzgesagt (proprietarul, 17:58: „trece regulile în regulile canalului”; date în `research/kurzgesagt-2026-12-10.md`):** (1) **AI aproape mereu în unghi** pe seria Gen Z (cele mai mari hituri recente ale lor: AI 24M, 11M, 8,9M); (2) **titluri scurte și tăioase** (3–7 cuvinte, afirmație cu emoție tare, „You”), testate ca variantă A/B lângă formula „Why Gen Z… (It's Not X)”; (3) **poveste personală cu miză**: Dan și Maya trec printr-o situație reală, nu doar ilustrează cifre (poveștile reale: 21M, 9,1M); (4) **puține videouri, fiecare foarte bun** (regula din 8 dec rămâne); (5) **versiuni actualizate** ale episoadelor care merg, când apar date noi. Nu copiem ritmul lor rar: un canal nou are nevoie de mai multe încercări |
| 2026-12-10 | **Primul model 3D (TRELLIS.2, cu acordul proprietarului pe cotă/credite, 19:00):** Maya realistă (Z-Image) → GLB 11 MB în 96 s prin `trellis.yml` (gradio_client, secretul `HF_WRITE_TOKEN`), `renders:models3d/maya_v1/`; previzualizare Blender CPU `blender/char3d/maya_turntable.py` → `graphics/char3d/maya_ref/maya_3d_trellis_v1.jpg`. Doar bust (poza era portret); fața din față și coada au artefacte. Pentru personaj întreg: imagine sursă cu corpul întreg, în picioare |
| 2026-12-10 | **Regulă (proprietarul, 23:13): fiecare video are ecran de final în ultimele 20 s cu elementul de abonare la canal + un video recomandat** (verificat pe ep. 001, 002, 003: toate îl au). Se pune la upload, înainte de publicare; se verifică pe pagina publică (`ytInitialPlayerResponse.endscreen`: un element CHANNEL + unul VIDEO) |
| 2026-12-13 | **Reguli noi după previzualizarea ep. 005 (proprietarul, 15:45: „să nu se mai repete vreodată”):** personajele așezate stau pe mobilă desenată (pat, scaun, canapea), nu în aer; în pat cu telefonul = întins, cap pe pernă; mâinile pe tastatură la laptop/telefon; cifrele și titlurile mari deschise la culoare cu contur gros închis; etichetele nu sunt tăiate de obiecte; părinții/bunicii desenați vizibil bătrâni; oamenii în vehicule stau înăuntru (decupați de caroserie); revizie a fiecărui desen înainte de randare; vocea cu lanț de studio și nivel constant (±2 dB). Detalii: `PIPELINE-episod-nou.md` 5b și 6b.14–20 |
