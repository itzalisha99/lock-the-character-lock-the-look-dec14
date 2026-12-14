#!/usr/bin/env python3
"""Write the LOCK-5 reusable AI video formula to /output/entry.txt."""

import os

FORMULA = """LOCK-5 (change only []):
1 ANCHOR once: front/side/back+6 expressions. Lock face[shape/eyes/brows], hair[cut/hex], skin hex, head:body, outfit[items/hex], 1 prop. LoRA/adapter or 3 hero refs; never prompt from memory.
2 SHOT:'[ANCHOR]+[action/expression]+[camera/lens/move]+[set/props]+[light]+[style/palette]; fixed seed, ref/LoRA .75. NEG:new face/hair/outfit,extra fingers,morph,text,watermark.'
3 CONTINUITY: seed+1/shot; last frame=next first; reuse bg plates; prop same hand/side; cut on action; match eyeline/direction.
4 SOUND: one voice[age/pitch/accent/pace]; dialogue first, .3s pauses, lip-sync to waveform (close M/B/P, round O). Ambience -24dB, music -18 ducked 6 under speech, SFX on visible contact; -14 LUFS.
5 FINISH: edit>2x upscale>24-48fps pans only>deflicker/denoise>inpaint hands/face from anchor; 1080x1920 H.264 25Mbps. REJECT if silhouette/hex/voice differs at thumbnail size: regenerate, never grade over drift. Drift:raise ref. Stiff:lower CFG. Flicker:lower motion."""


def verify_written(path: str) -> None:
    """Read the entry back and assert it is exactly the gated formula."""
    with open(path, "rb") as handle:
        raw = handle.read()
    text = raw.decode("utf-8")
    assert text == FORMULA, "entry.txt differs from the formula"
    assert 1 <= len(text) <= 1000, f"entry.txt is {len(text)} chars, gate is 1-1000"
    assert text.strip(), "entry.txt is only white space"
    for marker in ("ANCHOR", "SHOT:", "CONTINUITY", "SOUND", "FINISH", "REJECT"):
        assert marker in text, f"formula is missing its {marker} lock"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    if os.stat("/output").st_uid == os.getuid():
        os.chmod("/output", 0o755)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(FORMULA)
    os.chmod(path, 0o644)
    verify_written(path)


if __name__ == "__main__":
    main()
