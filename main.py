#!/usr/bin/env python3
"""Writes the AI animation video formula to /output/entry.txt.

The formula itself is the entry: a compact (999-character), repeatable
recipe that locks character, sound and quality across scenes, applied
scene by scene to 'Milo the Orange Cat and the Rain Lantern'.
"""
import os

ENTRY = """TEMPLATE:[STYLE]Pixar 3D,soft warm light,9:16,24fps [CHAR]{BLOCK}[ACTION/camera][SOUND] Neg:no redesign/outfit/morph
BLOCK(verbatim):Milo,orange tabby,big green eyes,blue knitted scarf,pink nose
TOOLS:SDXL(Kaggle T4),Runway Gen-4 I2V,ElevenLabs,CapCut,Topaz
WORKFLOW:1)Sheet:SDXL BLOCK+front/side/3-4,white bg,seed42017,1024x1024,steps30,CFG7->ref.png 2)Clips:ref.png+seed42017,CharRef/IP-Adapter0.85,5s,motion5,slow push-in 3)Reject if scarf/eyes differ;regen same seed
SOUND:Milo=ElevenLabs warm meow,fixed VoiceID,stability75,clarity85,reuse file.Music:1 piano loop 72BPM C.SFX:RainLoop01.wav all scenes.Mix-14LUFS
QUALITY:1080x1920,24fps,1 style,Topaz upscale,12Mbps H.264
S1:Milo alone,rain,lantern unlit,tracking,rain+piano.S2:Same ref/seed,lantern gold,rain->sparkles,meow once(same file),piano swell.S3:Same Milo,big umbrella,friends,share light,wide,rain soft,piano resolves
CARRY:End frame S(n)=ref S(n+1);copy BLOCK,seed,ref,VoiceID,music unchanged.Check:blue scarf?green eyes?42017?9:16?"""


def main() -> None:
    # The gate accepts only UTF-8 text of 1 to 1000 characters: fail loudly
    # here, before writing anything, if the formula ever drifts over it.
    assert 1 <= len(ENTRY) <= 1000, f"entry is {len(ENTRY)} characters"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
