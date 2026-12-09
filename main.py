"""make.fun entry: one instant noodle pack, one genius upgrade.

Writes a single line to $OUTPUT_DIR/entry.txt (default /output).
Gate: UTF-8, <= 180 characters, one sentence, not blank.

Criteria (ranked): the single best real upgrade to restaurant grade; delicious;
practical; vivid sensory detail; one upgrade only, not a list.

Candidates drafted (pass 1):
 1. Whisk a raw egg yolk into the hot drained noodles with a spoon of the broth.
 2. Cook the noodles in chicken stock instead of water.
 3. Stir white miso into the broth off the heat.
 4. Top with a jammy six-and-a-half-minute egg.
 5. Fry sliced garlic in oil until golden and pour it sizzling over the bowl.
 6. Melt a slice of American cheese over the top.
 7. Crack an egg into the boiling broth and stir into ribbons.
 8. Finish with a spoon of chilli crisp.
Pick: 5 - one move, a pan and two minutes, and it changes the whole bowl.
"""
import os

TEXT = (
    # Pass 3 (review): one-pack quantities; "sizzling garlic oil" names the one upgrade.
    "Fry two sliced garlic cloves in a tablespoon of oil until pale gold, then pour the "
    "sizzling garlic oil over the finished bowl so the broth turns nutty and fragrant."
)
LIMIT = 180


def check_gate(text: str) -> None:
    assert text.strip(), "entry is blank"
    assert "\n" not in text, "entry must be one line"
    assert len(text) <= LIMIT, f"entry is {len(text)} chars, cap {LIMIT}"


def main() -> None:
    check_gate(TEXT)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)
    print(f"wrote {len(TEXT)} chars")


if __name__ == "__main__":
    main()
