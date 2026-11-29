"""Build the self-contained Absurd Defenses page from the CSV sources."""

import csv
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent
COLUMNS = {"id", "category", "defense", "response"}
LEGACY_COLUMNS = {"id", "category", "title", "dialogue", "defense"}
DATA_MARKER = "__DEFENSE_DATA__"


def read_defenses(path):
    cases = []
    seen = set()
    with path.open(encoding="utf-8-sig", newline="") as file:
        reader = csv.DictReader(file, strict=True)
        header = reader.fieldnames or []
        columns = set(header)
        if len(header) != len(columns) or columns not in (COLUMNS, LEGACY_COLUMNS):
            raise ValueError("Expected CSV columns: id, category, defense, response")

        for row in reader:
            if None in row or any(value is None or not value.strip() for value in row.values()):
                raise ValueError(f"Missing or extra CSV cell near line {reader.line_num}")
            entry = {key: value.strip() for key, value in row.items()}
            case_id = entry["id"]
            if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", case_id) or case_id in seen:
                raise ValueError(f"Invalid or duplicate defense ID: {case_id}")
            seen.add(case_id)
            if columns == LEGACY_COLUMNS:
                # Older dialogues begin with the challenge and use the defense as the title.
                entry = {
                    "id": case_id,
                    "category": entry["category"],
                    "defense": entry["title"],
                    "response": entry["dialogue"].splitlines()[0].strip("“”"),
                }
            cases.append(entry)
    return cases


def read_commentary(path):
    commentary = {}
    with path.open(encoding="utf-8-sig", newline="") as file:
        reader = csv.reader(file, strict=True)
        if next(reader, None) != ["category", "commentary"]:
            raise ValueError("Expected categories.csv columns: category, commentary")
        for row in reader:
            if not row:
                continue
            if len(row) != 2 or not row[0].strip():
                raise ValueError(f"Invalid categories.csv row near line {reader.line_num}")
            category, note = (value.strip() for value in row)
            if category in commentary:
                raise ValueError(f"Duplicate category in categories.csv: {category}")
            commentary[category] = note
    return commentary


def main():
    try:
        cases = read_defenses(ROOT / "defenses.csv")
        commentary = read_commentary(ROOT / "categories.csv")
        template = (ROOT / "page.tmpl").read_text(encoding="utf-8")
        if template.count(DATA_MARKER) != 1:
            raise ValueError(f"Expected one {DATA_MARKER} marker in page.tmpl")
        # Prevent CSV text from closing the HTML script element.
        payload = {"defenses": cases, "commentary": commentary}
        data = json.dumps(payload, ensure_ascii=False, separators=(",", ":")).replace("<", "\\u003c")
        (ROOT / "index.html").write_text(template.replace(DATA_MARKER, data), encoding="utf-8")
    except (OSError, csv.Error, ValueError) as error:
        raise SystemExit(f"Build failed: {error}") from error
    print(f"Built index.html with {len(cases)} defenses.")


if __name__ == "__main__":
    main()
