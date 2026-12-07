# Best AI Video Formula for Animation — Lock Character, Sound & Quality

The submitted entry (`/output/entry.txt`, 999 characters, the gate limit is
1000) is the compact version of this formula. This file is the same formula
written out in full for a human creator rerunning it the next day.

## Prompt template

```
[STYLE] Pixar-style 3D, soft warm lighting, 9:16, 24fps
[CHAR]  {CHAR_BLOCK}
[ACTION / CAMERA] <what moves, how the camera moves>
[SOUND] <cue for this scene, using only the locked assets below>
Negative: no redesign, no new outfit, no morph, no extra characters
```

CHAR_BLOCK (copy verbatim into every scene, never paraphrase):
`Milo, orange tabby, big green eyes, blue knitted scarf, pink nose`
For a new character, replace this one block once, then freeze it.

## Character lock

1. Character sheet first, video second. Generate the sheet with SDXL
   (`stabilityai/stable-diffusion-xl-base-1.0`, fp16) on a free Kaggle T4:
   prompt = CHAR_BLOCK + "front view, side view, 3/4 view, white background",
   seed **42017**, 1024x1024, steps **30**, CFG **7.0**.
   This exact SDXL configuration (steps 30, CFG 7, 1024x1024, fixed seed)
   is the one already verified end-to-end on Kaggle free GPU in this
   workflow — a mascot image was generated there with a fixed seed (42)
   and reproduced from the same script and constants.
2. Pick the best sheet frame and save it as `ref.png`. That file, the seed
   42017 and the verbatim CHAR_BLOCK are carried into **every** scene job:
   Runway Gen-4 image-to-video with Character Reference / IP-Adapter
   strength **0.85**, seed locked at 42017.
3. Reject-and-regenerate rule: if the scarf is not blue or the eyes are not
   green, discard the clip and regenerate with the **same** seed and ref —
   never "fix" drift by editing the prompt wording.

## Sound lock

- One voice per character, fixed forever: Milo = one ElevenLabs voice,
  fixed Voice ID, stability **75**, clarity **85**. Generate the meow once,
  save the file, and reuse that same file in every scene. Never re-record
  or re-generate it per scene.
- Music plan: one gentle piano loop, **72 BPM, C major**, used as the single
  music stem for all scenes; only its volume/swell changes per scene.
- Sound design: one rain library track (`RainLoop01.wav`) under all scenes,
  so the acoustic space never changes. Mix in CapCut/FFmpeg to **-14 LUFS**.

## Quality lock

- Resolution/format fixed: **1080x1920 (9:16), 24 fps**, H.264, 12 Mbps.
- One style only: the [STYLE] line above appears word-for-word in every prompt.
- Motion: 5-second clips, motion strength **5**, slow push-in / tracking only;
  no fast pans (they break character consistency and cause flicker).
- Finish: Topaz (Proteus) upscale to 1080p, same settings for every clip.

## Workflow (step order)

1. Write CHAR_BLOCK. 2. SDXL sheet (seed 42017) -> `ref.png`.
3. Per scene: fill the template, attach `ref.png`, lock the seed.
4. Generate, check against the sheet, regenerate on drift (same seed).
5. Edit in scene order, lay the fixed voice file, piano stem and rain track.
6. Export at the locked quality settings; run the carry-over checklist.

## Applied to the example story — Milo and the Rain Lantern

- **Scene 1:** Milo alone, rain, lantern unlit, tracking shot.
  Sound: rain + piano only, no meow.
- **Scene 2:** Same ref/seed. Lantern lights warm gold, rain turns to
  sparkles. Sound: the locked meow file once, piano swells.
- **Scene 3:** Same Milo, big umbrella with friends, sharing the gold light,
  wide shot. Sound: rain softer, piano resolves; friends use their own
  fixed voice files if they speak.

## Carry-over between scenes

The end frame of scene N is saved and used as the starting reference for
scene N+1. CHAR_BLOCK, seed 42017, `ref.png`, the Voice ID and the music
stem are copied unchanged. Pre-export checklist: blue scarf? green eyes?
seed 42017? 9:16 / 24 fps? If any answer is no, regenerate that scene.
