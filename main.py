"""Corgi Astronaut Slurping Ramen in Zero Gravity.

Copies the bundled entry.png (1024x1024, under the 1 MiB gate) to the
output directory. Standard library only: the grading environment has
no imaging package, so the image bytes pass through untouched.

The picture: a cheerful corgi in a tiny spacesuit floats beside a round
window over Earth, slurping instant ramen with chopsticks while the one
endless noodle strand spirals in an orbit ring around its helmet, corn,
peas, egg and narutomaki riding the ring like moons, a sphere of broth
wobbling beside the cup — dinner become a small solar system, and the
corgi is eating its own orbit.
"""

import os
import sys


def main():
    base = os.path.dirname(os.path.abspath(__file__))
    out_dir = sys.argv[1] if len(sys.argv) > 1 else os.environ.get(
        "MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(base, "entry.png"), "rb") as f:
        payload = f.read()
    # Gate guard: whole PNG, at most 1 MiB (1024x1024 by construction).
    assert payload[:8] == b"\x89PNG\r\n\x1a\n", "entry.png is not a PNG"
    assert len(payload) <= 1_048_576, "entry.png exceeds the 1 MiB gate"
    dst = os.path.join(out_dir, "entry.png")
    with open(dst, "wb") as f:
        f.write(payload)
    os.chmod(dst, 0o644)


if __name__ == "__main__":
    main()
