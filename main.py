"""Write the Nightshift tagline entry to /output/entry.txt."""

from pathlib import Path

TAGLINE = (
    "Nightshift counts every real x402 agent payment on-chain. "
    "It corrects itself in public."
)


def main() -> None:
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(TAGLINE, encoding="utf-8")


if __name__ == "__main__":
    main()
