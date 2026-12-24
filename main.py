from pathlib import Path

SNACK_LINE = (
    "In one bowl, whisk 3 eggs into 1/2 cup cottage cheese with 1 tsp soy sauce; "
    "microwave 90 sec, stir, 60 sec until set, add black pepper: "
    "32g protein, skillet unemployed."
)


def write_entry(line: str) -> None:
    payload = f"{line}\n"
    for target in (Path("/output/entry.txt"), Path("entry.txt")):
        try:
            target.write_text(payload, encoding="utf-8")
            return
        except OSError:
            continue


def main() -> None:
    print(SNACK_LINE)
    write_entry(SNACK_LINE)


if __name__ == "__main__":
    main()
