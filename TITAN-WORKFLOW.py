#!/usr/bin/env python3
"""TITAN prompt development evidence workflow. Requires Python 3.10+ and the standard library.

Keep a portable evidence record beside prompt revisions, test inputs and evaluation artifacts.

    python TITAN-WORKFLOW.py init --task "Check the revised workbook"
    python TITAN-WORKFLOW.py track workbook.xlsx --id workbook
    python TITAN-WORKFLOW.py status
    python TITAN-WORKFLOW.py check --json

The default record is titan-work.json. Place --record before the command
to use another JSON work record.
Evidence paths resolve relative to the record. Track accepted versions under
distinct names and link findings to their evidence IDs. A recorded quote
checks UTF-8 text in addition to the file hash. Record attempts, selected and
returned models, terminal events, acceptance, and unresolved questions.

Status and check report record integrity separately from the task outcome.
A valid record can still have open questions. Use the original artifact or
a verified tool result to establish an acceptance outcome. This helper
checks recorded local files and reference syntax. Prompt design, authorized task execution and performance evaluation are described in
TITAN-DOM.md, TITAN-SYN.md, and TITAN-ARC.md.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
from pathlib import Path
import tempfile
from urllib.parse import urlsplit

COLLECTIONS = ("acceptance", "evidence", "attempts", "findings", "open")

def starter(task):
    return {
        "version": 1,
        "task": task,
        "acceptance": [],
        "evidence": [],
        "attempts": [],
        "findings": [],
        "open": [],
        "record_examples": {
            "acceptance": {"id": "AC1", "check": "Reopen the result and verify the approved total", "outcome": ""},
            "evidence": {"id": "source1", "url": "https://example.org/original", "date": "", "observation": ""},
            "attempts": {
                "id": "run1", "date": "", "selected_model": "", "returned_model": "",
                "surface": "", "client_version": "", "settings": {},
                "input_evidence": [], "tool_events": [], "terminal_event": "",
                "output_evidence": [], "resource_use": {}, "outcome": "",
            },
            "findings": {"id": "F1", "claim": "", "basis": "direct observation", "evidence": [], "reopen_with": ""},
            "open": {"id": "Q1", "question": "", "reopen_with": ""},
        },
    }

def load(path):
    data = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(data, dict):
        raise ValueError("The work record should be a JSON object.")
    return data

def save(path, data, *, new=False):
    payload = json.dumps(data, ensure_ascii=False, indent=2) + "\n"
    if new:
        with path.open("x", encoding="utf-8") as handle:
            handle.write(payload)
        return
    with tempfile.NamedTemporaryFile(
        mode="w", encoding="utf-8", dir=path.parent, delete=False
    ) as handle:
        temporary = Path(handle.name)
        try:
            handle.write(payload)
            handle.flush()
            os.fsync(handle.fileno())
        except BaseException:
            temporary.unlink(missing_ok=True)
            raise
    try:
        os.replace(temporary, path)
    finally:
        temporary.unlink(missing_ok=True)

def checksum(path):
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(65536), b""):
            digest.update(chunk)
    return digest.hexdigest()

def local_evidence(root, name):
    candidate = (root / name).resolve()
    if not candidate.is_relative_to(root):
        raise ValueError("Copy the evidence into the record folder to make its path portable.")
    return candidate

def is_text(value):
    return isinstance(value, str) and bool(value.strip())

def records(data, key, problems):
    value = data.get(key, [])
    if not isinstance(value, list):
        problems.append(f"{key}: expected a list of objects.")
        return []
    usable = []
    seen = set()
    for index, entry in enumerate(value, 1):
        if not isinstance(entry, dict) or not is_text(entry.get("id")):
            problems.append(f"{key} item {index}: add an id to identify this record.")
            continue
        name = entry["id"]
        if name in seen:
            problems.append(f"{key}: {name} appears more than once.")
        seen.add(name)
        usable.append(entry)
    return usable

def check_evidence(entry, folder):
    location = entry.get("path")
    url = entry.get("url")
    if location is None and url is None:
        return "Add a local path or a source link."
    if location is not None:
        if not is_text(location):
            return "Use a filename for the local evidence."
        try:
            file = local_evidence(folder, location)
            if not file.is_file():
                return f"Evidence file {location} is missing."
            if not is_text(entry.get("sha256")):
                return "Track the file to record its SHA-256."
            if checksum(file) != entry["sha256"].lower():
                return f"Evidence file {location} changed since its hash was recorded."
            quote = entry.get("quote")
            if quote is not None:
                if not is_text(quote):
                    return "Supply the exact quoted passage, or leave the quote field out."
                if quote not in file.read_bytes().decode("utf-8"):
                    return "The exact quoted passage was not found."
        except (OSError, ValueError) as error:
            return str(error)
    if url is not None:
        if not is_text(url):
            return "Supply the source URL."
        try:
            parsed = urlsplit(url)
        except ValueError:
            return "Use a valid HTTP or HTTPS source URL."
        if parsed.scheme not in ("https", "http") or not parsed.hostname:
            return "Use a valid HTTP or HTTPS source URL."
    return None

def verify(path, data):
    problems = []
    collections = {key: records(data, key, problems) for key in COLLECTIONS}
    evidence = {}
    for item in collections["evidence"]:
        issue = check_evidence(item, path.parent)
        evidence[item["id"]] = issue
        if issue:
            problems.append(f"evidence {item['id']}: {issue}")

    for key, fields in (
        ("findings", ("evidence",)),
        ("attempts", ("input_evidence", "output_evidence")),
    ):
        for entry in collections[key]:
            for field in fields:
                ids = entry.get(field, [])
                if not isinstance(ids, list) or not all(is_text(item) for item in ids):
                    problems.append(f"{key} {entry['id']}: {field} should be a list of evidence IDs.")
                    continue
                for item in ids:
                    if item not in evidence:
                        problems.append(f"{key} {entry['id']}: evidence {item} has no record.")
                    elif evidence[item]:
                        problems.append(f"{key} {entry['id']}: review evidence {item} before using this record.")

    needs_support = [
        entry["id"] for entry in collections["findings"]
        if not entry.get("evidence")
    ]

    open_questions = [
        {k: entry[k] for k in ("id", "question", "reopen_with") if k in entry}
        for entry in collections["open"]
    ]
    return {
        "task": data.get("task", ""),
        "counts": {key: len(rows) for key, rows in collections.items()},
        "problems": problems,
        "findings_without_evidence": needs_support,
        "open_questions": open_questions,
    }

def track(record, data, source, evidence_id, quote):
    file = source.resolve()
    if not file.is_file():
        raise ValueError(f"Evidence file {source} is missing.")
    relative = file.relative_to(record.parent).as_posix()
    if file == record:
        raise ValueError("Track source material and results in separate files from the work record.")
    rows = data.setdefault("evidence", [])
    if not isinstance(rows, list):
        raise ValueError("The evidence collection should be a list.")
    if not is_text(evidence_id):
        raise ValueError("Give the evidence a readable ID.")
    if any(isinstance(item, dict) and item.get("id") == evidence_id for item in rows):
        raise ValueError(f"The ID {evidence_id} already exists. Use a new ID to retain both versions.")
    entry = {"id": evidence_id, "path": relative, "sha256": checksum(file)}
    if quote is not None:
        entry["quote"] = quote
    issue = check_evidence(entry, record.parent)
    if issue:
        raise ValueError(issue)
    rows.append(entry)
    save(record, data)

def print_report(summary):
    print(summary["task"] or "TITAN work record")
    print(" | ".join(f"{key.replace('_', ' ')} {total}" for key, total in summary["counts"].items()))
    for question in summary["open_questions"]:
        print(f"Open {question['id']}  {question.get('question', '')}")
        if question.get("reopen_with"):
            print(f"  Reopen with {question['reopen_with']}")
    if summary["findings_without_evidence"]:
        print("Findings awaiting evidence  " + ", ".join(summary["findings_without_evidence"]))
    if summary["problems"]:
        for item in summary["problems"]:
            print(f"Review {item}")
    else:
        print("Recorded evidence and references checked.")

def main():
    parser = argparse.ArgumentParser(
        description="Start a TITAN work record, track local evidence and see what remains open."
    )
    parser.add_argument("--record", type=Path, default=Path("titan-work.json"), help="editable JSON work record")
    commands = parser.add_subparsers(dest="command", required=True)
    init = commands.add_parser("init", help="create a work record next to your evidence")
    init.add_argument("--task", default="", help="the requested artifact or decision")
    add = commands.add_parser("track", help="record a local evidence file and its hash")
    add.add_argument("file", type=Path)
    add.add_argument("--id", required=True, help="evidence ID used by linked findings")
    add.add_argument("--quote", help="exact UTF-8 passage to check when useful")
    for name, help_text in (
        ("status", "show progress, missing evidence and open questions"),
        ("check", "verify evidence and return status 1 when a recorded check fails"),
    ):
        command = commands.add_parser(name, help=help_text)
        command.add_argument("--json", action="store_true", help="print structured results")
    args = parser.parse_args()
    record = args.record.resolve()
    try:
        if args.command == "init":
            save(record, starter(args.task), new=True)
            print(f"Created {record}")
            return 0
        data = load(record)
        if args.command == "track":
            track(record, data, args.file, args.id, args.quote)
            print(f"Recorded evidence {args.id}")
            return 0
        summary = verify(record, data)
        if args.json:
            print(json.dumps(summary, ensure_ascii=False, indent=2))
        else:
            print_report(summary)
        return int(args.command == "check" and bool(summary["problems"]))
    except (OSError, ValueError) as error:
        parser.exit(2, f"{error}\n")

if __name__ == "__main__":
    raise SystemExit(main())
