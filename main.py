from pathlib import Path

LINE = (
    "Toast a soft bun; add ketchup, mustard, minced onion and two pickles, "
    "then a hot salted thin beef patty with melted American cheese; wrap and rest 60 seconds."
)

def main() -> None:
    assert 1 <= len(LINE) <= 160
    out = Path("output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LINE + "\n", encoding="utf-8")

if __name__ == "__main__":
    main()
