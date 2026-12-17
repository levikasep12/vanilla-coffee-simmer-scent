"""Write a luxury vanilla-coffee room scent recipe (kitchen ingredients).

Deterministic, standard library only. Writes the fixed recipe to
/output/entry.txt (the harness path), creating the directory first so
nothing depends on the current working directory.
"""

from pathlib import Path

TEXT = """Vanilla-Coffee Simmer Scent
You need: 500 ml water, 3 tbsp coarsely ground coffee, 2 tsp vanilla extract, 1 tsp cocoa powder, 1 cinnamon stick, 3 lightly crushed cardamom pods, 1 tsp brown sugar, a strip of orange peel.
1. Put everything in a small saucepan and bring just to a boil.
2. Drop to the lowest simmer, uncovered, for 20 minutes, never leaving it unattended; top up with hot water if it falls below half.
3. Turn off the heat and let the steam drift through the room; re-simmer the same pot once more that evening.
Scent: deep roasted coffee softened by warm vanilla, with cinnamon, cardamom and a bright orange lift, like a quiet hotel lounge. Room scent only; never apply to skin."""


def check(text: str) -> str:
    """Fail loudly rather than emit text outside the 1-800 gate."""
    if not 1 <= len(text) <= 800 or not text.strip():
        raise ValueError("text must be 1-800 characters")
    return text


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(check(TEXT) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
