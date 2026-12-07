# Voice design (CPU, free)

`voice-design.yml` builds the official ZONOS3-Mini C++/ggml CLI (`Zyphra/ZONOS3-Mini`, Apache-2.0 weights, MIT code)
on the GitHub runner's CPU and renders the candidates of `candidates.json` with the Voice Studio's steering controls.
No Hugging Face quota, no token, no browser.

Studio control → `--control` id (from `assets/steering/studio_bundle_mect60k_x10.json`, `ui.controls`):

| Studio | control id | range (safe) |
|---|---|---|
| Who: gender / age | `identity.gender` (− male, + female) / `identity.age` (+ older, ~8.7 years per unit) | ±3 (±2) |
| Who: pitch / intonation | `pitch.pitch` / `pitch.pitch_range` | ±3 (±2) |
| Accent: England, Scotland, Ireland, Wales, Australia, India, North America | `accents_en.british`, `.scottish`, `.irish`, `.welsh`, `.australian`, `.indian`, `.american` | 0–2 (1.5) |
| Texture: deep, bright, husky, raspy, soft, authority | `texture.deep`, `.shrill`, `.husky`, `.raspy`, `.soft`, `.authoritative` | 0–6 (4) |
| Room: phone ↔ studio | `room.clean` | −4…6 (−2…4) |
| Delivery: projection / pace / chatty / hesitation / liveliness | `delivery.whisper`−`delivery.loud` / `delivery.tempo` / `delivery.conversational` / `disfluency.disfluent` / `expressive.expressive` | see bundle |
| Mood: calm, happy, sad, angry, scared, confused | `emotions.serene` (×4 in the studio), `.happy`, `.sad`, `.angry`, `.scared`, `.confused`; axes `mood.valence`, `mood.arousal` | see bundle |
| Starting point "BBC newsreader" | `accents_en.british` 1.5, `texture.authoritative` 3, `room.clean` 2 | |

Base voices: `assets/default_voices/English/<name>.embedding.npy` of the ZONOS checkout (Cillian Irish M, Imogen British F,
Jett energetic M, Morgana F, Rupert British M = Thomas's base on the sister channel, Sakura F, Savannah American F,
Thaddeus announcer M, Willow F, Wyatt American M).
