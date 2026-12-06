"""Best AI Video Formula for Animation -- Lock Character, Sound & Quality.

Writes the formula as one text to /output/entry.txt (gate: 1-1000 chars).
The text is a compact, repeatable formula: prompt template, workflow,
tool chain and exact settings, with character, sound and quality locked
across every scene, applied scene by scene to Milo the Orange Cat.
"""

import os

HEADER = [
    "LOCK-3 FORMULA: Milo and the Rain Lantern",
    "CHARACTER (verbatim, every prompt): 'Milo, small orange tabby, big green eyes, blue knitted scarf.' Ref milo_ref.png; seed 42, CFG 7.",
    "TEMPLATE: [CHARACTER]+[action]+[light] | 9:16, 24fps, smooth motion, no text.",
]

PROCESS = [
    "WORKFLOW: storyboard > keyframe (ref locked) > image-to-video 5s > check vs sheet > upscale > edit.",
    "TOOLS: Midjourney v6, Runway Gen-4, ElevenLabs, Suno, CapCut.",
]

LOCKS = [
    "SOUND: Milo=ElevenLabs VX-042; rain loop -18dB; piano 72bpm, one track, duck -6dB under dialogue.",
    "QUALITY: 1080x1920, 24fps, Pixar-style 3D, motion 5/10, slow push-in, warm 'Golden Hour' LUT.",
]

SCENES = [
    "S1: Milo walks in gentle rain, lantern unlit, rain SFX only.",
    "S2: lantern lights warm gold, rain turns to sparkles; piano enters.",
    "S3: Milo shares the light with friends under one umbrella; meow (VX-042) + piano swell.",
]

FOOTER = [
    "HANDOFF: next scene starts from the previous last frame; same sheet/seed/voice/LUT. Log settings; regenerate drifting scenes only.",
]

LINES = HEADER + PROCESS + LOCKS + SCENES + FOOTER


def build_entry() -> str:
    """Assemble the formula text from its named sections, in order."""
    return "\n".join(LINES)


ENTRY = build_entry()


def resolve_output_dir() -> str:
    """Output directory for the entry file.

    Honours OUTPUT_DIR when set, otherwise the standard /output gate dir.
    """
    return os.environ.get("OUTPUT_DIR", "/output")


def main() -> None:
    entry = build_entry()
    if not 1 <= len(entry) <= 1000:
        raise SystemExit(f"entry length {len(entry)} outside gate 1-1000")
    out_path = os.environ.get(
        "ENTRY_OUTPUT", os.path.join(resolve_output_dir(), "entry.txt")
    )
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(entry)
    print(f"wrote {out_path} ({len(entry)} chars)")


if __name__ == "__main__":
    main()
