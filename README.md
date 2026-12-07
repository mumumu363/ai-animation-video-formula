# AI Animation Video Formula — Lock Character, Sound & Quality

A compact, repeatable formula for AI animation video: prompt template,
workflow, tool chain and exact settings that hold one character, one
sound and one look across every scene.

- `main.py` writes the formula (999 characters) to `/output/entry.txt`.
- `FORMULA.md` is the same formula written out in full, applied scene by
  scene to the example story "Milo the Orange Cat and the Rain Lantern".

Character lock: character sheet + fixed seed 42017 + `ref.png` reference
image carried into every scene. Sound lock: one fixed ElevenLabs voice
file per character, one piano stem, one rain track. Quality lock:
1080x1920, 24 fps, one Pixar-style 3D style line, fixed motion settings,
Topaz upscale.

The SDXL sheet step (steps 30, CFG 7, 1024x1024, fixed seed, Kaggle free
T4 GPU) is verified working in this workflow.
