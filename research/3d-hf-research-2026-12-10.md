# 3D în stil Kurzgesagt — research Hugging Face (10 dec 2026, fără cotă/credite)

- Kurzgesagt = în principal 2D vectorial (Illustrator + After Effects) + elemente 3D (Cinema 4D); 8–12 săptămâni / video cu 2–3 animatori. Calitatea vine din ilustrație, nu din AI 3D.
- HF trending „3d”: TRELLIS.2-4B (Microsoft, MIT, imagine → mesh PBR, GPU ≥ 24 GB → doar ZeroGPU/cotă);
  Stable Fast 3D (Stability, gratuit sub $1M venit, mesh low-poly, intrare 512 px); Qwen3.5-4B-3D-Coder / GLB-3D-Coder
  (Apache-2.0, generează cod Three.js, preview, stil low-poly); Hunyuan3D 2.1 (licență tencent-hunyuan-community,
  de verificat teritoriul UE înainte de orice folosire); SAM 3D Objects (gated, SAM License, Gaussian splats) — nepotrivit.
- Probă gratuită pe CPU (Blender 4.2 Cycles, umbrire „toon” din emisie, 12 sample-uri, ~9 s/cadru 1080p):
  `blender/kurz_test/kurz_planet.py` → `renders:blender/kurz_planet.mp4` (10 s: planetă cu inele, lună, sateliți, stele, push-in).
- Probă personaje 3D (Dan și Maya ca marionete rotunde, aceeași mărime, pe o planetă mică; clipit, salut cu mâna,
  vorbit, capete care se întorc, cameră care se rotește): `blender/kurz_test/kurz_chars.py` → `renders:blender/kurz_chars.mp4`.
  ~4–6 s/cadru 1080p pe CPU. Limite: corp din piese rigide (fără articulații moi), fețe simple, umbrire „în trepte”.
