"""Reproduce the private, worksheet-specific NPHC 2024 Table1 geographic crosswalk."""

import argparse
import csv
import hashlib
import json
from collections import Counter, defaultdict
from pathlib import Path
from xml.etree import ElementTree
from zipfile import ZipFile

from .acquire import atomic

DIGEST = "609d74158d2aeace11c2ca64df6ae882fd7482886f2184494628cf1e32f6b202"
STYLES = {
    "21": "district/city style",
    "18": "county style",
    "19": "subcounty style",
    "22": "parish style",
    "24": "national",
}
LEVELS = tuple(STYLES.values())


def workbook_rows(path):
    with path.open("rb") as source:
        digest = hashlib.sha256()
        while chunk := source.read(1024 * 1024):
            digest.update(chunk)
        if digest.hexdigest() != DIGEST:
            raise ValueError("Workbook differs from the reviewed NPHC 2024 file")
        with ZipFile(source) as workbook:
            strings = [
                "".join(t.text or "" for t in s.findall(".//{*}t"))
                for s in ElementTree.fromstring(workbook.read("xl/sharedStrings.xml"))
            ]
            with workbook.open("xl/worksheets/sheet2.xml") as sheet:
                for _, row in ElementTree.iterparse(sheet, events=("end",)):
                    if not row.tag.endswith("}row") or int(row.attrib["r"]) < 7:
                        continue
                    name, *counts = row.findall("{*}c")
                    yield (
                        int(row.attrib["r"]),
                        STYLES[name.attrib["s"]],
                        strings[int(name.findtext("{*}v"))],
                        tuple(int(c.findtext("{*}v")) for c in counts),
                    )
                    row.clear()


def crosswalk(path, directory):
    rows = list(workbook_rows(path))
    national_row, level, _, _ = rows[-1]
    if level != "national":
        raise ValueError("Expected a closing national row")
    prefix = f"ugdata:{DIGEST}:Table1:"
    counts_by_row = {}
    children = defaultdict(list)
    parents = {}
    totals = defaultdict(Counter)
    directory.mkdir(parents=True, exist_ok=True)
    with (directory / "table1-crosswalk.csv").open("w", newline="", encoding="utf-8") as out:
        writer = csv.writer(out)
        writer.writerow(
            [
                "ugdata_row_id",
                "worksheet_row",
                "source_label",
                "source_style_level",
                "parent_row_id",
                "official_code",
                "census_reference_night",
            ]
        )
        for number, level, label, counts in rows:
            if len(counts) != 3 or counts[0] + counts[1] != counts[2]:
                raise ValueError(f"Unreconciled sex components at row {number}")
            depth = LEVELS.index(level)
            parent = (
                None if level == "national" else national_row if depth == 0 else parents[depth - 1]
            )
            parents[depth] = number
            if parent is not None:
                children[parent].append(number)
            counts_by_row[number] = counts
            totals[level].update(dict(zip(("male", "female", "total"), counts, strict=True)))
            writer.writerow(
                [
                    prefix + str(number),
                    number,
                    label,
                    level,
                    prefix + str(parent) if parent else "",
                    "",
                    "2024-05-09",
                ]
            )
    residuals = []
    for number, level, label, original in rows:
        if level == "parish style":
            continue
        residual = [
            value - sum(counts_by_row[c][i] for c in children[number])
            for i, value in enumerate(original)
        ]
        if any(residual):
            residuals.append(
                dict(
                    row=number,
                    label=label,
                    children=len(children[number]),
                    male=residual[0],
                    female=residual[1],
                    total=residual[2],
                )
            )
    result = dict(
        workbook_sha256=DIGEST,
        worksheet="Table1",
        source_rows=len(rows),
        counts_by_style=dict(Counter(r[1] for r in rows)),
        population_by_style=totals,
        parent_residuals=residuals,
    )
    atomic(directory / "table1-quality.json", (json.dumps(result, indent=2) + "\n").encode())
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("workbook", type=Path)
    parser.add_argument("--output", type=Path, default=Path(".work/census-geography"))
    options = parser.parse_args()
    print(json.dumps(crosswalk(options.workbook, options.output), indent=2))
