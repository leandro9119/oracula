"""Build one Reality Seed per case from the reviewed Brazilian market evidence."""

import argparse
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1] / "docs/experiments/finnest"
CONTEXT = ROOT / "context"
SNAPSHOT = "2026-12-28"

# Keep direct answers, prices, public reviews and competing messages out of
# spontaneous-response pilots. The same case file serves every variant.
PRESETS = {
    "01": "HH2 HH3 DB2 OF1",
    "02": "DB1 HH2 OF1 AI4",
    "03": "DB2 OF1 OF3 AI4",
    "04": "HH3 DB3 OF1 OF4",
    "05": "DB1 HH2 HH4 HH5",
    "06": "DB1 DB2 OF1 OF3",
    "07": "HH2 HH4 DB2 OF1",
    "08": "AI4 AI3 DB2 OF1",
    "09": "CX1 CX3 DB2 OF1 CX6 CX7 CX8 CX9",
    "10": "DB1 DB2 HH4 OF1",
    "11": "DB1 HH2 DB3 OF1",
    "12": "DB2 OF1 OF6",
    "13": "DB1 DB2 HH3 OF1 OF3 AI4",
}


def read_evidence(paths=None):
    records = {}
    for path in paths or sorted(CONTEXT.glob("*.md")):
        for line in path.read_text(encoding="utf-8").splitlines():
            match = re.match(r"^\[([A-Z]+[0-9]+)\] ", line)
            if not match:
                continue
            key = match[1]
            if key in records or len(line) > 380 or not line.endswith(".") or "://" in line:
                raise ValueError(f"Invalid or duplicate evidence record {key} in {path}")
            records[key] = line
    return records


def build(case, records, ids=None, portuguese=False):
    folder, = ROOT.glob(f"{case}-*")
    if portuguese:
        folder = folder / "pt-BR"
    seed = (folder / "seed.md").read_text(encoding="utf-8").strip()
    selected = PRESETS[case].split() if ids is None else ids
    if portuguese:
        translations = read_evidence([CONTEXT / "pt-BR.txt"])
        records = {**records, **translations}
    context = [records[key] for key in dict.fromkeys(selected)]
    boundary = (
        f"## Brazil | Public market evidence reviewed {SNAPSHOT}\n\n"
        "The fictional scenario ends above. The observations below describe separate "
        "populations and services. They do not describe Finnest or its participants. "
        "Sources are background references, outside the cast. No participant is "
        "assumed to know these figures or to hold the majority view."
    )
    if portuguese:
        boundary = (
            f"## Brasil | Evidências públicas revisadas em {SNAPSHOT}\n\n"
            "O cenário fictício termina acima. Os dados abaixo descrevem populações e serviços "
            "distintos. Não descrevem o Finnest nem seus participantes. As fontes ficam fora "
            "do elenco. Não se presume que os participantes conheçam esses números ou "
            "compartilhem a opinião da maioria."
        )
    return "\n\n".join([seed, boundary, *context]) + "\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path, help="Directory for uploadable Markdown files")
    parser.add_argument("--case", choices=PRESETS, help="Default builds all cases")
    parser.add_argument("--ids", nargs="+", help="Replace the selected case's evidence IDs")
    args = parser.parse_args()
    records = read_evidence()
    if args.ids and (not args.case or set(args.ids) - records.keys()):
        parser.error("--ids requires a single --case and known evidence IDs")
    args.output.mkdir(exist_ok=True, parents=True)
    for case in [args.case] if args.case else PRESETS:
        for pt in ([False, True] if case == "02" else [False]):
            content = build(case, records, args.ids, pt)
            name = f"FIN-{case}{'-pt-BR' if pt else ''}-{SNAPSHOT}.md"
            path = args.output / name
            if path.exists() and path.read_text(encoding="utf-8") != content:
                parser.error(f"Use a new directory to avoid replacing {path}")
            path.write_text(content, encoding="utf-8")
            print(f"{name}  {len(content)} characters")


if __name__ == "__main__":
    main()
