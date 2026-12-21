#!/usr/bin/env python3
"""Offline validation for CJ-166's 50 two-page allusion-inventory tasks."""

import hashlib
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ALLOCATION = ROOT / "solving/findings/CJ-166__primummobile__task-allocation.json"
QUEUE = ROOT / "solving/WORK_QUEUE.md"
SOURCE = ROOT / "Cains_Jawbone_full_text.md"
SOURCE_SHA256 = "5e9ffc32260da79fb450df55d839e16ebd682c1ddf3841f46a6199b83810d9ad"
QUEUE_HEADER = ("Priority", "Task", "Scope", "Expected output", "Depends on", "Status")


def row_cells(line):
    line = line.strip()
    if not (line.startswith("|") and line.endswith("|")):
        return None
    parts = re.split(r"(?<!\\)\|", line)
    return tuple(part.strip().replace(r"\|", "|") for part in parts[1:-1])


def queue_rows():
    lines = QUEUE.read_text(encoding="utf-8").splitlines()
    header_index = next(
        (i for i, line in enumerate(lines) if row_cells(line) == QUEUE_HEADER), None
    )
    if header_index is None:
        raise ValueError("queue header not found")
    rows = []
    for line in lines[header_index + 2 :]:
        if not line.lstrip().startswith("|"):
            if rows:
                break
            continue
        cells = row_cells(line)
        if cells is not None and len(cells) == 6:
            rows.append(cells)
    return rows


def main():
    errors = []
    try:
        data = json.loads(ALLOCATION.read_text(encoding="utf-8"))
    except Exception as exc:
        print(f"cannot read allocation record: {exc}", file=sys.stderr)
        return 1

    units = data.get("units", [])
    expected = [
        (f"CJ-{167 + i}", 2 * i + 1, 2 * i + 2) for i in range(50)
    ]
    actual = [(u.get("task"), u.get("start"), u.get("end")) for u in units]
    if actual != expected:
        errors.append("allocation units are not exactly CJ-167–CJ-216 in two-page order")
    if len({u.get("new_task_comment") for u in units}) != 50:
        errors.append("NEW-TASK URLs are not unique")
    for unit in units:
        url = unit.get("new_task_comment", "")
        if not url.startswith(
            "https://github.com/jetmanmuller/Cains-Jawbone/issues/6#issuecomment-"
        ):
            errors.append(f"{unit.get('task')}: invalid NEW-TASK URL")

    source_bytes = SOURCE.read_bytes()
    digest = hashlib.sha256(source_bytes).hexdigest()
    if digest != SOURCE_SHA256:
        errors.append(f"primary-source hash changed: {digest}")
    headings = [int(n) for n in re.findall(r"(?m)^## Page (\d+)$", source_bytes.decode("utf-8"))]
    if headings != list(range(1, 101)):
        errors.append("primary source does not contain ordered printed Page 1–100 headings")

    try:
        rows = queue_rows()
    except Exception as exc:
        print(f"cannot parse queue: {exc}", file=sys.stderr)
        return 1
    by_task = {}
    priorities = set()
    for cells in rows:
        priority, task, scope, output, dependencies, raw_status = cells
        if not priority.isdigit() or int(priority) in priorities:
            errors.append(f"invalid or duplicate priority {priority} for {task}")
        priorities.add(priority)
        if task in by_task:
            errors.append(f"duplicate queue task {task}")
        by_task[task] = cells

    parent = by_task.get("CJ-166")
    if parent is None:
        errors.append("missing parent queue row CJ-166")
    elif not parent[5].startswith("DONE"):
        errors.append("CJ-166 must be DONE when the 50 child rows are OPEN")

    for task, start, end in expected:
        cells = by_task.get(task)
        if cells is None:
            errors.append(f"missing queue row {task}")
            continue
        _, _, scope, output, dependencies, raw_status = cells
        if not raw_status.startswith("OPEN"):
            errors.append(f"{task} must remain OPEN for a future claim")
        unit = next(u for u in units if u.get("task") == task)
        if unit["new_task_comment"] not in raw_status:
            errors.append(f"{task} does not link its NEW-TASK comment")
        if f"Pages {start}–{end}" not in scope:
            errors.append(f"{task} scope does not name Pages {start}–{end}")
        for phrase in ("Step 4", "exact Page N", "confidence", "falsifier", "no ordering"):
            if phrase not in scope:
                errors.append(f"{task} scope lacks required boundary/evidence phrase: {phrase}")
        if "both pages" not in output or "independent" not in output:
            errors.append(f"{task} output lacks full-page review or independent-review handoff")
        deps = set(re.findall(r"CJ-\d+", dependencies))
        if "CJ-166" not in deps:
            errors.append(f"{task} does not depend on planning parent CJ-166")
        inventories = {
            "CJ-003": (1, 25),
            "CJ-004": (26, 50),
            "CJ-005": (51, 75),
            "CJ-006": (76, 100),
        }
        for inventory, (lo, hi) in inventories.items():
            if start <= hi and end >= lo and inventory not in deps:
                errors.append(f"{task} lacks relevant inventory dependency {inventory}")

    if errors:
        print("\n".join(errors), file=sys.stderr)
        return 1
    print(
        f"Task plan OK: {len(units)} units, Pages 1–100 exactly once, "
        f"100 headings, source SHA-256 {digest}."
    )
    return 0


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] != "--check":
        print(f"usage: {sys.argv[0]} [--check]", file=sys.stderr)
        sys.exit(2)
    sys.exit(main())
