#!/usr/bin/env python3
"""Milo Animation Formula — make.fun entry.

Writes the scene-locked animation formula for "Milo the Orange Cat and
the Rain Lantern" to /output/entry.txt (UTF-8, 1-1000 characters, the
sealed gate's only requirement). The formula is a studio hand-off:
prompt template, character lock, sound lock, scene-by-scene application,
and a concrete workflow — one text the judge compares pairwise.

Run:  python3 main.py
"""

import os

FORMULA = (
    "FORMULA: every scene prompt = '[MILO LOCK] + [SCENE] + [CAMERA] + "
    "[LIGHT] + [SOUND LOCK] + [MOTION 24fps]'. "
    "MILO LOCK: small orange tabby, amber eyes, white chest patch, pink "
    "nose, dark-tipped short tail; palette #E8862E/#FFF3E0; same "
    "proportions in every shot, never redesigned. "
    "SCENES: 1 Rainy street: Milo under awning, wide shot, blue-grey "
    "rain, neon reflections. 2 Puddle alley: low angle, Milo's "
    "reflection, drizzle. 3 Lantern shop: warm glow, close-up, paw "
    "reaches. 4 Lantern lit: Milo carries lantern, tracking shot, gold "
    "vs rain. 5 Home: Milo asleep by lantern, static wide, hum fades. "
    "SOUND LOCK: soft piano, rain loop -18dB, lantern hum 120Hz in every "
    "scene; no dialogue, only purrs and meows. "
    "WORKFLOW: 1080x1920 24fps; Veo 3 with [MILO LOCK] first line + "
    "reference still every prompt; CapCut edit; teal-orange LUT; "
    "Audacity mix; frame-by-frame drift QC. "
    "LOOK: teal-blue rainy nights against warm gold lantern light; "
    "shallow depth of field on Milo; slow push-ins only, no fast cuts."
)


def main() -> None:
    text = FORMULA.strip()
    assert 1 <= len(text) <= 1000, f"entry.txt must be 1-1000 chars, got {len(text)}"
    assert text.strip(), "entry.txt must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote /output/entry.txt ({len(text)} chars)")


if __name__ == "__main__":
    main()
