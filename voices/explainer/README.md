# Vocea pentru canalul nou „How it works?” (candidate, 6 dec 2026)

Generate în ZONOS3 Voice Studio (Space `Zyphra/ZONOS3-Mini`, Apache-2.0), Auto oprit, același text de test,
din creditele HF (acordul proprietarului, 6 dec 2026). Salvate și în „Your voices” din Voice Studio (browserul proprietarului).
Nu folosesc vocea lui Thomas (Siphon Narrator v1).

Text de test: „Ever wondered what's really going on inside your phone? There are about fifteen billion tiny switches in there,
flicking on and off faster than you can blink. Sounds complicated? Don't worry. By the end of this video, it'll feel as simple
as a light switch. Well... almost.”

| Fișier | Bază | WHO | Room | Delivery | Mood | Accent | Durată |
|---|---|---|---|---|---|---|---|
| `v1_wyatt_warm.wav` („Explainer US M1 warm”) | Wyatt en American M 1 | ~35 ani, neutru, pitch 0, intonație +0,8 | +5,9 studio | proj +0,4 · pace +0,6 · chatty +0,7 · hes 0 · live +1,5 | Happy ×4 | home (american) | 22,1 s |
| `v2_jett_young.wav` („Explainer US M2 young”) | Jett en energetic M 1 | ~28 ani, neutru, pitch 0, intonație +1,2 | +5,9 studio | proj 0 · pace +0,5 · chatty +1,6 · hes 0 · live +2,5 | Happy ×4 | North America 0,90 | 15,8 s |
| `v3_savannah_warm.wav` („Explainer US F1 warm”) | Savannah en American F 1 | ~32 ani, neutru, pitch 0, intonație +1,0 | +5,9 studio | proj 0 · pace +0,4 · chatty +1,2 · hes 0 · live +2,0 | Happy ×4 | home (american) | 17,5 s |

Pasul următor, după alegerea proprietarului: referință de 45–60 s cu vocea aleasă + amprentă (`model.embed_speaker`),
ca la `presenter/siphon_narrator_v1_embedding.pt`; apoi generarea pe CPU în Actions.
