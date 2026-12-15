#!/usr/bin/env python3
"""Offline integrity checks for the solving workflow indexes (standard library only)."""

import re
import sys
from pathlib import Path
from urllib.parse import unquote, urlsplit


QUEUE_HEADER = ("Priority", "Task", "Scope", "Expected output", "Depends on", "Status")
HISTORY_HEADER = ("Date", "Agent", "Task", "Branch / PR", "Artifacts", "Outcome / status")
TASK = re.compile(r"\bCJ-\d{3,}\b")
LINK = re.compile(r"(?<!!)\[[^\]\n]+\]\(\s*(<[^>\n]+>|[^\s)]+)(?:\s+[\"'][^)\n]*[\"'])?\s*\)")
SEPARATOR = re.compile(r"^\s*\|(?:\s*:?-+:?\s*\|)+\s*$")
CONFLICT = re.compile(r"^(?:<{7}|={7}|>{7})(?:\s|$)")


def row_cells(line):
    """Read a pipe-delimited Markdown table row, respecting escaped pipes."""
    line = line.strip()
    if not (line.startswith("|") and line.endswith("|")):
        return None
    parts = re.split(r"(?<!\\)\|", line)
    return tuple(part.strip().replace(r"\|", "|") for part in parts[1:-1])


def table(path, header, errors):
    lines = path.read_text(encoding="utf-8").splitlines()
    header_index = next((i for i, line in enumerate(lines) if row_cells(line) == header), None)
    if header_index is None:
        errors.append(f"{path}: missing table header: {' | '.join(header)}")
        return []
    if header_index + 1 >= len(lines) or not SEPARATOR.fullmatch(lines[header_index + 1]):
        errors.append(f"{path}:{header_index + 2}: missing table separator")

    rows = []
    saw_gap = False
    for i in range(header_index + 2, len(lines)):
        line = lines[i]
        if not line.lstrip().startswith("|"):
            saw_gap = True
            continue
        cells = row_cells(line)
        if cells is None or len(cells) != len(header):
            errors.append(f"{path}:{i + 1}: malformed table row ({len(header)} columns required)")
            continue
        if saw_gap:
            errors.append(f"{path}:{i + 1}: table row outside the contiguous table")
        rows.append((i + 1, cells))
    if not rows:
        errors.append(f"{path}: no table rows")
    return rows


def status(value):
    match = re.match(r"^\**(OPEN|CLAIMED|BLOCKED|DONE)\b", value)
    return match.group(1) if match else None


def links(value):
    for match in LINK.finditer(value):
        target = match.group(1).strip("<>")
        yield target


def local_links(path, errors):
    for line_number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        for target in links(line):
            parsed = urlsplit(target)
            if parsed.scheme or parsed.netloc or not parsed.path:
                continue
            destination = path.parent / unquote(parsed.path)
            if not destination.exists():
                errors.append(f"{path}:{line_number}: broken local link: {target}")


def validate(root):
    errors = []
    queue = root / "solving" / "WORK_QUEUE.md"
    history = root / "solving" / "HISTORY.md"
    for path in (queue, history):
        for line_number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
            if CONFLICT.match(line):
                errors.append(f"{path}:{line_number}: unresolved conflict marker")

    queue_rows = table(queue, QUEUE_HEADER, errors)
    by_task = {}
    priorities = set()
    previous_priority = 0
    for line_number, cells in queue_rows:
        priority, task, _, _, dependencies, raw_status = cells
        if not priority.isdigit() or int(priority) < 1:
            errors.append(f"{queue}:{line_number}: invalid priority: {priority}")
        else:
            priority = int(priority)
            if priority in priorities:
                errors.append(f"{queue}:{line_number}: duplicate priority: {priority}")
            if priority < previous_priority:
                errors.append(f"{queue}:{line_number}: priority is out of order: {priority}")
            priorities.add(priority)
            previous_priority = priority
        if not TASK.fullmatch(task):
            errors.append(f"{queue}:{line_number}: invalid task ID: {task}")
        if task in by_task:
            errors.append(f"{queue}:{line_number}: duplicate task: {task} (first at line {by_task[task][0]})")
        task_status = status(raw_status)
        if task_status is None:
            errors.append(f"{queue}:{line_number}: invalid status: {raw_status}")
        elif task_status == "DONE" and not any(links(raw_status)):
            errors.append(f"{queue}:{line_number}: DONE task needs a PR/finding link")
        by_task[task] = (line_number, task_status, TASK.findall(dependencies))

    for task, (line_number, task_status, dependencies) in by_task.items():
        for dependency in dependencies:
            if dependency not in by_task:
                errors.append(f"{queue}:{line_number}: {task} has unknown dependency: {dependency}")
            elif dependency == task:
                errors.append(f"{queue}:{line_number}: {task} cannot depend on itself")
            elif task_status == "OPEN" and by_task[dependency][1] != "DONE":
                errors.append(f"{queue}:{line_number}: OPEN {task} has a non-DONE dependency: {dependency}")

    history_rows = table(history, HISTORY_HEADER, errors)
    seen_rows = set()
    seen_logs = set()
    for line_number, cells in history_rows:
        date, agent, task, _, artifacts, _ = cells
        if not re.fullmatch(r"\d{8}", date):
            errors.append(f"{history}:{line_number}: date must use yyyymmdd: {date}")
        if not agent or not task:
            errors.append(f"{history}:{line_number}: agent and task must be present")
        if cells in seen_rows:
            errors.append(f"{history}:{line_number}: duplicate history row")
        seen_rows.add(cells)
        for target in links(artifacts):
            if target.startswith("history/") and not urlsplit(target).scheme:
                key = (agent, task, target)
                if key in seen_logs:
                    errors.append(f"{history}:{line_number}: duplicate session-log reference: {target}")
                seen_logs.add(key)

    paths = {root / "README.md", root / "solving" / "README.md", root / "solving" / "DISPATCHED.md", queue, history}
    paths.update((root / "solving" / "history").glob("*.md"))
    for path in sorted(paths):
        local_links(path, errors)
    return errors, len(by_task), len(history_rows)


def main():
    root = Path(__file__).resolve().parents[2]
    errors, tasks, runs = validate(root)
    if errors:
        print("\n".join(errors), file=sys.stderr)
        return 1
    print(f"Workflow indexes OK: {tasks} unique queue tasks, {runs} history rows; local links resolve.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
