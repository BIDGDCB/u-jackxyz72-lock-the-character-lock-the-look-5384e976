"""Entry for make.fun competition u-jackxyz72-lock-the-character-lock-the-look-5384e976: writes the entry text to /output/entry.txt."""
import os

TEXT = 'LOCK PIP THE FOX — reuse every shot.\n1 REF SHEET: front/side/back/3-4, 6 expressions, 4 poses, palette. Anchors, never change: round amber face, cream muzzle, flopped LEFT ear, teal scarf, mustard satchel, head:body 1:2.5.\n2 SHOT: [ref image] "Pip, identical face/ear/scarf/satchel, claymation 3D, soft window light" + [one action] + [locked-off 35mm, eye-level] + [same set/props]. Negative: morphing, extra limbs, new outfit, text.\n3 CONTINUITY: seed 4217 always; character LoRA 0.8, ref weight 0.9; same wardrobe/props/background plate; start from previous last frame; cut on action, match eyeline/screen direction.\n4 SOUND: one cloned voice (warm alto, 150wpm); record dialogue FIRST, animate to it, lip-sync pass; room tone, piano -18dB, SFX on action beats only.\n5 QC/EXPORT: check anchors frame-by-frame; denoise+deflicker; upscale 2x, 24fps; 1080x1920 H.264, -14 LUFS.\nFIX: face drifts→ref up, motion down; scarf changes→inpaint; lips off→re-time dialogue; flicker→lock seed, lower CFG.'


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(TEXT)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as f:
            f.write(TEXT)


if __name__ == "__main__":
    main()
