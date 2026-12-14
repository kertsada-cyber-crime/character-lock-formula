"""Nara Lock Formula — reusable AI video formula for a short animated story.

Writes one dense, concrete formula that keeps one original character
recognizable across every scene, shot, expression and pose, with one
steady voice and a polished finish, to ``$MAKEFUN_OUTPUT_DIR/entry.txt``
(gate: 1-1000 UTF-8 characters).

The formula: a character reference sheet with identity anchors, a
scene/shot prompt template, continuity rules (seed, reference image,
LoRA/adapter, wardrobe, props, backgrounds, transitions), a sound lock
(voice profile, dialogue timing, lip-sync, ambience, music, SFX),
quality control (upscale, frame interpolation, artifact/flicker/drift
fixes, export settings) and a troubleshooting checklist — applied to
"Nara, the young lighthouse keeper", an original character.

Stdlib only. Deterministic: same output on every run.
"""

import os

# The formula, one line per entry; blank strings are paragraph breaks.
# Total length is asserted to stay inside the 1-1000 character gate.
FORMULA_LINES = [
    "NARA LOCK FORMULA",
    "CHARACTER: Nara, lighthouse keeper: round face, freckles, black bob+red ribbon, yellow raincoat, teal boots. Sheet: front, 3/4, profile, full-body, 3 expressions, neutral light. Anchor nara_ref.png; LoRA NARA-LOCK, 15-20 shots; else --cref + --cw 100.",
    "",
    "TEMPLATE: [STYLE] Nara [ACTION], [CAMERA], [LIGHT], seed 7319, ref nara_ref.png, LoRA 0.8. NEG: extra limbs, changed face, outfit swap, blur, flicker.",
    "",
    "CONTINUITY: same seed+ref+LoRA every shot; last frame N = first frame N+1; freeze wardrobe, props, background; 0.5s crossfade.",
    "",
    "SOUND: voice 'Nara-bright' (clone, stability 45, similarity 80) all scenes; lines <=8 words; lip-sync phoneme pass; ambience -20dB, music 70BPM, SFX on beats.",
    "",
    "QUALITY: upscale 2x, 24fps, deflicker; drift: regen same seed, compare to nara_ref.png, reject changed face/outfit. Export 1080p H.264, -14 LUFS.",
    "",
    "FIX: face drifts -> ref 0.75->0.9; voice shifts -> re-clone same 30s; flicker -> motion 5/10 + deflicker; outfit changes -> re-attach ref.",
]


def build_formula():
    """Join the formula lines; the result must fit the 1-1000 char gate."""
    text = "\n".join(FORMULA_LINES)
    if not 1 <= len(text) <= 1000:
        raise ValueError(
            "formula must be 1-1000 characters, got %d" % len(text)
        )
    if not text.strip():
        raise ValueError("formula must not be only whitespace")
    return text


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    text = build_formula()
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    os.chmod(path, 0o644)
    print("wrote %s: %d characters" % (path, len(text)))


if __name__ == "__main__":
    main()
