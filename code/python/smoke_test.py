"""Quick smoke test to verify Python execution inside the repo."""

from pathlib import Path


def main() -> None:
    root = Path(__file__).resolve().parents[2]
    print(f"WSL Codex works | project root: {root}")


if __name__ == "__main__":
    main()
