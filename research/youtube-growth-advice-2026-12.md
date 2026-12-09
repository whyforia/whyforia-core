# Sfaturi de creștere de la marii creatori „YouTube despre YouTube” — ce aplicăm la Whyforia

Research făcut pe 9 dec 2026 (cererea proprietarului, 21:16). Abonații sunt măsurați din YouTube (căutare de canale, `ytInitialData`) în aceeași zi. Sfaturile sunt rezumate în cuvintele noastre din interviuri, transcrieri și rezumate publice (sursele sunt la final). **Am păstrat doar ce se poate aplica pe formatul nostru:** explicații animate 2D, fără față pe ecran, narator AI, subiecte de masă, un video pe săptămână.

## Pe cine am ascultat

| Sursă | Mărime (9 dec 2026) | De ce contează |
|---|---|---|
| MrBeast (ghidul intern de producție scurs în 2024) | 30,9M abonați pe canalul afișat la căutare | cel mai mare creator; ghidul lui e despre metrici și primul minut |
| Kurzgesagt | 25,9M | cel mai mare canal de explicații animate (deja în regulile noastre din 8 dec) |
| Jenny Hoyos | 12,4M | hook-uri și poveste; „găleți” de conținut pentru spectatori care revin |
| Think Media | 3,54M | educație despre YouTube |
| vidIQ | 2,47M | educație despre YouTube, ghiduri 2026 |
| Colin and Samir | 1,64M | interviuri cu sute de creatori mari; compilația „YouTube Playbook” |
| DecodingYT | 1,2M | analize de canale mari |
| TubeBuddy | 945k | educație despre YouTube |
| Roberto Blake | 643k | educație despre YouTube |
| Paddy Galloway | 534k (+ strateg pentru MrBeast, Red Bull, Jesser, Ryan Trahan; ~10 miliarde de vizualizări) | cel mai citat strateg de „idee + ambalaj” |
| Film Booth (Ed Lawrence) | 374k | specializat pe **canale educaționale** — cel mai apropiat de noi |

## Ce luăm (aplicabil la noi)

### 1. Ideea și „ambalajul” (titlu + thumbnail) se fac ÎNAINTE de script
- **Paddy Galloway:** YouTube e o platformă de „click și vizionare”; creatorii mici pun ~5% din efort în idee, titlu și thumbnail, cei mari ~30%. Un astrofotograf a trecut de la 2–3k la peste 1M pe video doar schimbând felul în care își ambalează ideile.
- **Paddy:** dacă o idee nu poate fi făcută într-un thumbnail simplu și clickabil, nu mai e o idee bună: se renunță la ea.
- **Film Booth:** greșeala principală a canalelor educaționale e prezentarea ideii și ambalajul, nu calitatea videoului; se alege ideea cea mai interesantă, se ambalează, apoi se construiește un video care îndeplinește exact promisiunea ambalajului.
- **La noi:** la ep. 001 thumbnail-ul s-a făcut după video și a avut 3% CTR; abia după research am ajuns la M3/M4. **De acum:** la alegerea subiectului se scriu 10–30 de titluri și 2–3 schițe de thumbnail din cod; subiectul trece doar dacă cel puțin o schiță e clară la mărimea de telefon.

### 2. Cinci filtre pentru o idee (Paddy Galloway, rezumat vidIQ)
O idee bună: (1) atrage și spectatorii fideli, și pe cei ocazionali, și pe cei noi; (2) se transformă ușor într-un thumbnail; (3) pare nouă; (4) combină unul sau mai multe formate virale; (5) stârnește entuziasm real când o povestești altcuiva.
- **La noi:** cele 5 întrebări intră în `research/epNNN-topic.md`, lângă testul de cerere și de interes recent.

### 3. „Cunoscut, dar neașteptat” și formate furate din alte nișe
- **Paddy:** videoul trebuie să pară familiar în nișa lui, dar cu o răsucire; formatele dovedite („$1 vs $100”, „10 minute vs 24 de ore”, „cel mai rapid X vs Y”) se mută în nișe noi, unde par proaspete. Creatorii mari nu reinventează roata: pornesc de la ce a mers deja și fac mai bine.
- **Ali Abdaal (via Colin and Samir):** aproape orice video educațional poate fi o listă cu o promisiune clară.
- **La noi:** formatele cu cerere măsurată (secțiunea 4 din `CLAUDE.md`: „Every X Explained”, „Every Level of X”, „Your Life as Every Rank”, „Year by Year”) se aplică pe subiectele noastre. Exemplu: AI 2027 → „Your life in 2027, 2030 and 2035”.

### 4. Thumbnail-ul
- **Paddy:** schimbări mici de thumbnail pot da creșteri foarte mari (un video vechi a ajuns la ~40× mai multe vizualizări pe zi după un thumbnail mai bun); contrastul vizibil (niveluri, „înainte/după”, „X vs Y”) atrage.
- **Cleo Abram:** thumbnail-ul face parte din poveste, împreună cu titlul; nu pune tot videoul în titlu și thumbnail, lasă loc de curiozitate.
- **vidIQ 2026:** un singur punct focal; titlu, thumbnail și subiect = o singură promisiune.
- **La noi:** confirmă ce am văzut azi pe „AI 2027” (videourile mari: fond închis, 2–4 cuvinte, o singură față sau un singur obiect puternic). **Reguli:** un punct focal (de preferat o față mare a unui personaj al episodului, cu expresie exagerată); 2–4 cuvinte care completează titlul; verificare la mărimea de telefon; **test A/B la fiecare video**; după ~48 h, dacă CTR e sub ~4%, se refac thumbnail-urile vechi (inclusiv la episoadele anterioare).

### 5. Primul minut și structura (MrBeast, Nick DiGiovanni, Jenny Hoyos)
- **MrBeast:** trei metrici: CTR, durata medie de vizionare (AVD) și procentul mediu vizionat (AVP); primul minut e cel mai important, pentru că acolo pleacă cei mai mulți; el confirmă că promisiunea din thumbnail se ține; apoi minutele 1–3 și 3–6 au și ele rolul lor.
- **Nick DiGiovanni:** în ~7 secunde livrezi ce au promis titlul și thumbnail-ul; pe la 15–30 s un hook nou (ce urmează să vadă); o „hartă” care arată cât a rămas.
- **MrBeast:** la videourile lungi, o a doua linie narativă și un moment de re-captare pe la jumătate.
- **Try Guys:** după marea dezvăluire, videoul se încheie repede.
- **Jenny Hoyos:** hook scurt (sub 3 s), clar și fără sunet, care **prefigurează** conflictul și ce primești la final.
- **La noi:** completează `retention-psychology.md`. **Reguli noi:** prima imagine = exact scena din thumbnail; la 15–30 s naratorul spune ce urmează (harta episodului); un moment de re-captare la jumătate; după ultima dezvăluire, maximum ~30–45 s până la final.

### 6. Povestea, nu lista de fapte
- **George Blackman (scenaristul lui Ali Abdaal):** fiecare segment rezolvă o problemă și ridică alta; ritmul vine din problemele noi, nu din tăieturi rapide; între segmente nu lași gol.
- **„Dar / așa că” în loc de „și apoi”** (South Park, via Colin and Samir) — deja în regulile noastre.
- **Mark Rober:** „ascunde legumele”: ambalajul e spectaculos, lecția stă în interiorul poveștii.
- **Film Booth:** spectatorul trebuie să se simtă deștept; metaforele fac ideile ușoare (se potrivește cu regula „o metaforă vizuală pe idee”).
- **La noi:** personajele inventate ale fiecărui episod (Dan și Maya, omul obișnuit din AI 2027) sunt „omul de care să-ți pese”; păstrăm asta.

### 7. Format repetabil și „găleți” pentru spectatorii care revin
- **Jenny Hoyos:** „gălețile” (serii de același tip) aduc cea mai mare parte din spectatorii care revin.
- **Paddy:** când un format merge, îl repeți până nu mai merge, chiar dacă apar copii.
- **Colin and Samir / vidIQ:** consecvența înseamnă un format repetabil, nu un program rigid; canalul e un CV, deci fără videouri în afara direcției.
- **La noi:** cele două direcții încercate („Predicții verificate” și „generații / de ce nu mai…”) devin serii cu playlist propriu și titluri recognoscibile. Pentru alegerea direcției, cifrele ep. 001 și ep. 002 la 7 zile decid (proprietarul alege).

### 8. Bancă de idei și lansare
- **MatPat:** înainte de a intra într-o nișă se urmăresc canalele din ea; se strâng ~100 de idei de titluri; lansarea are mai multe videouri deodată.
- **La noi:** `research/idea-bank.md` cu titluri-candidat pe fiecare direcție, fiecare cu testul de cerere + interes recent bifat sau nu.

## Ce NU luăm (nu se aplică formatului nostru)
- Fața creatorului în thumbnail și pe ecran, emoția „pe cameră” (Ryan Trahan, Linus) → la noi rolul îl joacă expresiile exagerate ale personajelor desenate.
- „De ce sunt eu omul potrivit să-ți spun asta” (Nick DiGiovanni) → la noi autoritatea vine din surse (în descriere), nu din persoana naratorului.
- Colaborări cu alți creatori și promovare din alt public existent: nu avem încă un public.
- Postarea zilnică / producția în masă: contrazice regula noastră anti-„inauthentic content” (`CLAUDE.md` 4.4).
- Shorts ca motor principal (Jenny Hoyos): doar ca experiment, după ce o direcție lungă prinde.

## Surse
- Colin and Samir, „The New Rules of YouTube From Paddy Galloway” (7 lecții): https://www.colinandsamir.com/resources/the-new-rules-of-youtube-from-paddy-galloway
- Compilația Colin and Samir „The YouTube Playbook in 37 Minutes” (transcriere editată): https://thetranscriptdesk.substack.com/p/the-youtube-playbook-in-37-minutes
- vidIQ, „YouTube Expert Reveals His Viral Video Formula” (cele 5 principii ale lui Paddy): https://rosetta.to/u/vidiq/youtube-expert-reveals-his-viral-video-formula
- Creator Science (Jay Clouse) cu Paddy Galloway: https://podcast.creatorscience.com/paddy-galloway/
- Creator Science cu Ed Lawrence (Film Booth): https://podcast.creatorscience.com/ed-lawrence/ ; Creators On Air cu Ed Lawrence: https://wf-origin.passionfroot.me/creators-on-air/mastering-youtube-strategies-with-ed-lawrence
- Ghidul MrBeast („How to Succeed in MrBeast Production”), rezumate: https://simonwillison.net/2024/Sep/15/how-to-succeed-in-mrbeast-production/ , https://www.creatorhandbook.net/leaked-document-allegedly-reveals-mrbeasts-secrets-to-youtube-success-the-key-takeaways/
- vidIQ cu Jenny Hoyos: https://rosetta.to/u/vidiq/how-jenny-hoyos-actually-makes-viral-shorts
- vidIQ, ghidul de creștere 2026: https://vidiq.com/blog/post/grow-youtube-channel/
