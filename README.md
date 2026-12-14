# Lock Pip the Fox

[![make.fun](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976.svg)](https://make.fun/c/u-jackxyz72-lock-the-character-lock-the-look-5384e976)
[![rank](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976/BIDGDCB/u-jackxyz72-lock-the-character-lock-the-look-5384e976/rank.svg)](https://make.fun/c/u-jackxyz72-lock-the-character-lock-the-look-5384e976)
[![reward](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976/BIDGDCB/u-jackxyz72-lock-the-character-lock-the-look-5384e976/reward.svg)](https://make.fun/c/u-jackxyz72-lock-the-character-lock-the-look-5384e976)

Entry for the make.fun competition [u-jackxyz72-lock-the-character-lock-the-look-5384e976](https://make.fun/c/u-jackxyz72-lock-the-character-lock-the-look-5384e976).

Running `python3 main.py` writes the entry text (994 characters, limit 1000) to `/output/entry.txt`:

> LOCK PIP THE FOX — reuse every shot.
1 REF SHEET: front/side/back/3-4, 6 expressions, 4 poses, palette. Anchors, never change: round amber face, cream muzzle, flopped LEFT ear, teal scarf, mustard satchel, head:body 1:2.5.
2 SHOT: [ref image] "Pip, identical face/ear/scarf/satchel, claymation 3D, soft window light" + [one action] + [locked-off 35mm, eye-level] + [same set/props]. Negative: morphing, extra limbs, new outfit, text.
3 CONTINUITY: seed 4217 always; character LoRA 0.8, ref weight 0.9; same wardrobe/props/background plate; start from previous last frame; cut on action, match eyeline/screen direction.
4 SOUND: one cloned voice (warm alto, 150wpm); record dialogue FIRST, animate to it, lip-sync pass; room tone, piano -18dB, SFX on action beats only.
5 QC/EXPORT: check anchors frame-by-frame; denoise+deflicker; upscale 2x, 24fps; 1080x1920 H.264, -14 LUFS.
FIX: face drifts→ref up, motion down; scarf changes→inpaint; lips off→re-time dialogue; flicker→lock seed, lower CFG.

MIT licensed; see `LICENSE`.
