"""Sauvage at Home: write the DIY recipe entry text."""

import os

# Original inspired-by formula, measured for a 10 ml home blend.
RECIPE = (
    "Sauvage-inspired home blend (original, not the commercial formula). "
    "Concentrate for 10 ml: ambroxan 1.2 ml (10% in DPG), bergamot oil 0.9 ml, "
    "lavender oil 0.7 ml, Sichuan pepper oil 0.25 ml, star anise oil 0.12 ml, "
    "vanilla absolute 0.35 ml, Iso E Super 0.8 ml, hedione 0.6 ml, "
    "cedarwood 0.3 ml, DPG to 2.0 ml total concentrate. Order: dissolve "
    "ambroxan and vanilla in DPG first, add Iso E/hedione/cedar, then "
    "lavender, pepper, anise, bergamot last. Rest sealed, dark, 7 days, "
    "shaking daily. Dilute 2 ml concentrate into 8 ml perfumer's alcohol "
    "(20% parfum), macerate 14 more days, chill 24h, filter. Safety: "
    "patch-test 24h, keep away from flame (flammable alcohol), ventilate "
    "while blending, store cool/dark, never ingest, keep off broken skin."
)


def main() -> None:
    # Gate: entry text must stay within the 1000-character cap.
    assert 1 <= len(RECIPE) <= 1000, len(RECIPE)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
