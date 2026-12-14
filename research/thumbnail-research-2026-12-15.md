# Thumbnail-uri: ce merge în nișa „Why Gen Z…” (măsurat 15 dec 2026)

Cererea proprietarului (15 dec, 00:25): research mai amănunțit pe thumbnail, apoi aplicat până la capăt.

## Metoda
- 8 căutări YouTube (filtru „Video”), citit `ytInitialData`: why gen z, gen z sex recession, why gen z stopped dating, gen z can't get a job, why gen z isn't having kids, gen z explained, gen z loneliness, why young people are. 150 de videouri unice.
- Păstrate cele din ultimele ~12 luni cu ≥80k vizualizări: **66**. Primele 35 puse pe o grilă și citite vizual, lângă thumbnail-urile noastre.
- CTR-ul nostru (Studio, 16 nov–13 dec): ep. 001 **4,8%** (11,1k afișări), ep. 002 **2,8%** (21,5k), ep. 003 **3,4%** (234). Media 3,5%.

## Câștigătorii (selecție)
| Vizualizări | Vechime | Canal | Titlu | Ce are thumbnail-ul |
|---|---|---|---|---|
| 2,58M | 1 lună | Channel 5 | Investigating Gen Z's Sex Recession | colaj dens, etichetă „GEN-Z SEX RECESSION” |
| 2,19M | 1 lună | Hawk Live Economics (2D) | Why Employers HATE Gen Z | „YOU'RE **FIRED**”, alb + galben, uriaș; 5 personaje desenate care pleacă cu cutia |
| 2,19M | 10 luni | Damon Cassidy | Why Gen Z GAVE UP Having Kids | **“YOU'RE SELFISH”** între ghilimele + un obiect-metaforă mare (biberon din bani) |
| 1,88M | 2 luni | Hawk Live Economics (2D) | Why Gen Z Refuses To Be Loyal… | „NO MORE ASS-KISSING”, personaj desenat în mișcare |
| 1,74M | 8 luni | Ashley Embers (2D) | …birth rate is none of Gen Z's business | **“NEVERMIND…”** între ghilimele, scenă desenată densă |
| 1,31M | 5 luni | Damon Cassidy | Gen Z Has Become UNEMPLOYABLE | „DISASTER”, un obiect mare |
| 1,16M | 3 luni | Casey Simpson | Why Gen Z Isn't Having Sex | față mare, expresie puternică |
| 864k | 3 luni | The Infographics Show (2D) | Why Gen Z DON'T WANT Kids | „NEXT DEPRESSION”, clădire „CLOSED”, culori vii |
| 598k | — | Burdie | No Jobs | o față-emoji care plânge, cât tot cadrul |
| 583k | — | Ashley Embers (2D) | Dating in 2026 | „NEVERMIND…”, telefon, $0.00 |

## Ce fac ei și noi nu (v1)
1. **Fundal luminos și saturat** (galben, cyan, roz), nu închis/mat. Ale noastre: bleumarin, gri-maro, roz stins.
2. **Acuzația spusă generației, între ghilimele**, ca text uriaș: „YOU'RE SELFISH”, „YOU'RE FIRED”, „NEVERMIND…”. Formatul nostru „(It's Not X)” e exact asta: mitul = acuzația. 1–3 cuvinte, alb cu un cuvânt galben, contur gros + umbră, pe toată lățimea de sus.
3. **O față mare cu emoție exagerată** (lacrimi, transpirație, dinți strânși, roșeață) — capul ~45% din înălțime. Ale noastre: personaje mici sau medii, fețe calme.
4. **Un obiect-metaforă desenat mare** (biberonul din bani, cutia de concediere, clădirea „CLOSED”).
5. **Cadru plin**, fără spațiu gol. Ale noastre: mult gol.
6. Ep. 001 (singurul cu CTR 4,8%) e cel mai apropiat: cadru plin, text tare, culoare.

## Ce am făcut (15 dec)
- `whyforia-ep005/thumbnails/make_v2_research.py` (Cairo, kit02, personajele noastre) → `thumbnails/v2/`, copiate în `thumbnails/final/` din fiecare repo:
  - ep. 003: Zoe care plânge sub un munte de aplicări REJECTED — J1 „“JUST TRY **HARDER.**”” / J2 „“**LAZY.**””
  - ep. 004: Maya cu dinții strânși, body de bebeluș cu eticheta **$303,418** (S8, LendingTree 2026) — K1 „“JUST HAVE **KIDS!**”” / K2 „“**SELFISH?**””
  - ep. 005: Dan roșu în obraji la un chat AI plin de inimi, Maya mică în spate — S1 „“SHE'S NOT **REAL.**”” / S2 „REPLACED BY **AI.**”
- Teste A/B cu 3 variante: thumbnail-ul vechi + cele două noi. Măsoară întâi dacă stilul nou bate stilul vechi, apoi care text câștigă. Metrica: cota de timp de vizionare din Test & Compare + CTR la 48 h.

## Reguli noi pentru thumbnail (de la ep. 006)
1. Fundal luminos, saturat, cu raze/gradient; niciodată închis la seria Gen Z.
2. Textul = acuzația (mitul din titlu) între ghilimele, 1–3 cuvinte, Bebas Neue, alb + un cuvânt galben, contur gros + umbră, se încadrează automat în lățime.
3. Un personaj fix (Dan/Maya) cu capul ~45% din înălțime și emoție exagerată (lacrimi/transpirație/dinți/roșeață).
4. Un obiect-metaforă mare, legat de un fapt din fișă (cifrele de pe thumbnail doar din surse).
5. Cadru plin; verificat la mărimea de telefon (320 px).
6. Fiecare video pornește cu 3 variante în Test & Compare: 2 texte pe aceeași imagine + o imagine diferită.
