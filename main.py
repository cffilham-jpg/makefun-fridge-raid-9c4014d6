"""Write and verify one deterministic breakfast recipe for the contest.
Eggs, peas and yogurt oats balance protein, cost and a ten-minute pan routine.
"""

import hashlib
import os
import tempfile
from pathlib import Path

TEXT = """Egg-and-Oats Power Pan
Serves 1. 10 minutes. About 32g protein (using Greek yogurt with 10g/100g).
Ingredients: 2 eggs; 40g quick oats; 100g plain Greek yogurt; 1 slice bread; 50g frozen peas; 1 tsp oil; 1/8 tsp salt; 1/8 tsp black pepper; 1/4 tsp chili flakes; 120ml boiling water; 1 tbsp water.
1. Pour 120ml boiling water over oats in a bowl; cover with a plate for 3 minutes.
2. Meanwhile, toast bread in a dry pan over medium heat, 1 minute per side; set aside.
3. Add peas and 1 tbsp water to the pan; stir for 2 minutes until hot and the water evaporates.
4. Beat eggs with salt and pepper. Add oil, then eggs to peas; stir over medium-low heat for 2 minutes until just set.
5. Stir half the yogurt into oats. Top with eggs, remaining yogurt and chili flakes. Eat with crisp toast."""
CHAR_LIMIT = 1000


def _resolve_output_dir() -> Path:
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        path = Path(env_dir)
        path.mkdir(parents=True, exist_ok=True)
        return path
    for candidate in (Path("/output"), Path("out")):
        try:
            candidate.mkdir(parents=True, exist_ok=True)
            return candidate
        except OSError:
            continue
    return Path(tempfile.mkdtemp(prefix="makefun-fridge-raid-9c4014d6-"))


def validate(path: Path) -> None:
    data = path.read_bytes()
    text = data.decode("utf-8")
    if text != TEXT:
        raise ValueError("entry.txt differs from the selected recipe TEXT")
    if not 1 <= len(text) <= CHAR_LIMIT:
        raise ValueError("entry.txt must contain between 1 and 1000 characters")
    if text.endswith("\n"):
        raise ValueError("entry.txt has a forbidden trailing newline")
    if text != text.strip():
        raise ValueError("entry.txt has leading or trailing whitespace")


def main() -> None:
    out_dir = _resolve_output_dir()
    entry = out_dir / "entry.txt"
    entry.write_bytes(TEXT.encode("utf-8"))
    validate(entry)
    print(hashlib.sha256(TEXT.encode("utf-8")).hexdigest())


if __name__ == "__main__":
    main()
