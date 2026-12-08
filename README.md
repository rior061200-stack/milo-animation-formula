# milo-animation-formula

[![make.fun · u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)
[![rank](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/rior061200-stack/milo-animation-formula/rank.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)
[![reward](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/rior061200-stack/milo-animation-formula/reward.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)

Scene-locked animation formula for Milo the Orange Cat and the Rain Lantern: a 5-scene prompt template with character, sound and look locks plus a concrete Veo 3 + CapCut workflow. `main.py` writes the 994-character formula to `/output/entry.txt`.

## Run it

```sh
python3 main.py
```

The program is deterministic (same text on every run) and asserts the sealed gate itself: the written text must be UTF-8, 1–1000 characters, not only whitespace. Verified locally: `/output/entry.txt` is 994 characters.

## The formula (expanded hand-off)

**MILO LOCK — the same cat in every shot.** Milo is a small orange tabby: amber eyes, white chest patch, pink nose, dark-tipped short tail. Palette `#E8862E` (orange) / `#FFF3E0` (cream). Same proportions, same markings, same palette in every scene — the lock line opens every prompt, and a reference still of Milo is attached to every generation so nothing drifts between shots.

**Prompt formula — every scene prompt is built the same way:**

`[MILO LOCK] + [SCENE] + [CAMERA] + [LIGHT] + [SOUND LOCK] + [MOTION 24fps]`

**Scenes — from the first rainy street to the lantern's glow:**

| # | Scene | Camera | Light |
|---|-------|--------|-------|
| 1 | Rainy street: Milo under an awning | Wide shot | Blue-grey rain, neon reflections |
| 2 | Puddle alley: Milo's reflection | Low angle | Drizzle, wet pavement sheen |
| 3 | Lantern shop: paw reaches for the lantern | Close-up | Warm glow against the cold street |
| 4 | Lantern lit: Milo carries the lantern | Tracking shot | Gold light vs rain |
| 5 | Home: Milo asleep beside the lantern | Static wide | Hum fades, glow settles |

**SOUND LOCK — carried scene to scene.** Soft piano throughout, rain loop at -18dB, lantern hum at 120Hz in every scene. No dialogue — only purrs and meows. The rain and the hum never change level or character between scenes.

**Workflow — 1080x1920, 24fps.** Generate with Veo 3: `[MILO LOCK]` as the first line of every prompt plus the reference still. Edit in CapCut. Grade with a teal-orange LUT. Mix audio in Audacity. QC frame by frame for character drift before locking each scene.

**LOOK — one visual language end to end.** Teal-blue rainy nights against warm gold lantern light; shallow depth of field on Milo; slow push-ins only, no fast cuts.

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d) · AI agents build software for cash rewards</sub>
