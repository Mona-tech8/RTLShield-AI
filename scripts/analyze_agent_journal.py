#!/usr/bin/env python3
"""Analyze agymesh peer-to-peer communication records in journal.jsonl."""

from __future__ import annotations

import argparse
import json
import sys
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path

if __package__ is None and str(Path(__file__).resolve().parent) not in sys.path:
    sys.path.insert(0, str(Path(__file__).resolve().parent))

from qa_common import CheckResult, find_repo_root, print_result


def _load_expected_agents(team_json_path: Path) -> set[str]:
    """Read expected agent names from agymesh/team.json when available."""
    if not team_json_path.exists():
        return {"master", "researcher", "writer", "detector", "fixer"}
    data = json.loads(team_json_path.read_text(encoding="utf-8"))
    agents = {a["name"] for a in data.get("agents", []) if "name" in a}
    if "name" in data.get("master", {}):
        agents.add(data["master"]["name"])
    return agents


def analyze_agent_journal(
    repo_root: Path,
    journal_path: Path | None = None,
    team_json_path: Path | None = None,
) -> CheckResult:
    """Validate and summarize all records in qa_evidence/agymesh_logs/journal.jsonl."""
    target_journal = journal_path or (repo_root / "qa_evidence" / "agymesh_logs" / "journal.jsonl")
    target_team = team_json_path or (repo_root / "agymesh" / "team.json")
    errors: list[str] = []
    warnings: list[str] = []

    if not target_journal.exists():
        return CheckResult(
            name="Agent Journal Analysis",
            passed=False,
            summary=f"Missing journal file: {target_journal}",
            errors=[f"Missing journal file: {target_journal}"],
        )

    expected_agents = _load_expected_agents(target_team)
    records: list[dict[str, object]] = []
    for lineno, raw in enumerate(target_journal.read_text(encoding="utf-8").splitlines(), start=1):
        if not raw.strip():
            continue
        try:
            rec = json.loads(raw)
        except json.JSONDecodeError as exc:
            errors.append(f"Line {lineno}: Invalid JSON ({exc})")
            continue
        if not isinstance(rec, dict):
            errors.append(f"Line {lineno}: Expected JSON object")
            continue
        records.append(rec)

    event_counts: Counter[str] = Counter()
    kind_counts: Counter[str] = Counter()
    sender_counts: Counter[str] = Counter()
    recipient_counts: Counter[str] = Counter()
    join_agents: Counter[str] = Counter()
    timestamps: list[float] = []
    send_ids: set[str] = set()
    reply_refs: list[tuple[int, str]] = []

    for idx, rec in enumerate(records, start=1):
        t_val = rec.get("t")
        if isinstance(t_val, (int, float)):
            timestamps.append(float(t_val))
        else:
            errors.append(f"Record {idx}: Missing numeric timestamp 't'")

        event = rec.get("event")
        if not isinstance(event, str) or not event:
            errors.append(f"Record {idx}: Missing 'event' field")
            continue
        event_counts[event] += 1

        if event == "join":
            agent_name = rec.get("name")
            if not isinstance(agent_name, str) or not agent_name:
                errors.append(f"Record {idx}: Join event missing 'name'")
            else:
                join_agents[agent_name] += 1
                if agent_name not in expected_agents:
                    errors.append(f"Record {idx}: Unknown agent '{agent_name}' in join event")
        elif event == "send":
            sender = rec.get("sender")
            recipient = rec.get("to")
            kind = rec.get("kind")
            msg_id = rec.get("id")
            if not isinstance(sender, str) or not sender:
                errors.append(f"Record {idx}: Send event missing 'sender'")
            else:
                sender_counts[sender] += 1
                if sender not in expected_agents:
                    errors.append(f"Record {idx}: Unknown sender '{sender}'")
            if isinstance(recipient, str) and recipient:
                recipient_counts[recipient] += 1
                if recipient not in expected_agents:
                    errors.append(f"Record {idx}: Unknown recipient '{recipient}'")
            if isinstance(kind, str) and kind:
                kind_counts[kind] += 1
            else:
                errors.append(f"Record {idx}: Send event missing 'kind'")
            if isinstance(msg_id, str) and msg_id:
                send_ids.add(msg_id)
            else:
                errors.append(f"Record {idx}: Send event missing 'id'")
            reply_to = rec.get("reply_to")
            if isinstance(reply_to, str) and reply_to:
                reply_refs.append((idx, reply_to))
        else:
            warnings.append(f"Record {idx}: Unrecognized event type '{event}'")

    orphan_replies = [f"Record {idx} -> {ref}" for idx, ref in reply_refs if ref not in send_ids]
    if orphan_replies:
        warnings.append(f"{len(orphan_replies)} reply_to reference(s) point outside journal window")

    missing_senders = sorted((expected_agents) - set(sender_counts.keys()))
    if missing_senders:
        errors.append(f"Expected agents with 0 sent messages: {', '.join(missing_senders)}")

    time_span_s = round(max(timestamps) - min(timestamps), 2) if timestamps else 0.0
    first_iso = (
        datetime.fromtimestamp(min(timestamps), tz=timezone.utc).isoformat() if timestamps else ""
    )
    last_iso = (
        datetime.fromtimestamp(max(timestamps), tz=timezone.utc).isoformat() if timestamps else ""
    )

    passed = len(errors) == 0 and len(records) > 0
    summary = (
        f"{len(records)} events ({event_counts.get('send', 0)} send, {event_counts.get('join', 0)} join); "
        f"kinds={dict(kind_counts)}; {len(sender_counts)}/{len(expected_agents)} active senders; "
        f"paired replies={len(reply_refs) - len(orphan_replies)}/{len(reply_refs)}."
    )
    return CheckResult(
        name="Agent Journal Analysis",
        passed=passed,
        summary=summary,
        errors=errors,
        warnings=warnings,
        metrics={
            "total_records": len(records),
            "event_counts": dict(event_counts),
            "kind_counts": dict(kind_counts),
            "sender_counts": dict(sender_counts),
            "recipient_counts": dict(recipient_counts),
            "join_counts": dict(join_agents),
            "paired_replies": len(reply_refs) - len(orphan_replies),
            "total_replies_with_ref": len(reply_refs),
            "duration_seconds": time_span_s,
            "first_timestamp_utc": first_iso,
            "last_timestamp_utc": last_iso,
        },
    )


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Analyze RTLShield AI agymesh journal.jsonl.")
    parser.add_argument("--root", type=Path, default=None, help="Repository root path.")
    parser.add_argument("--journal", type=Path, default=None, help="Override path to journal.jsonl.")
    parser.add_argument("--json", action="store_true", help="Output result as JSON.")
    args = parser.parse_args(argv)

    repo_root = (args.root or find_repo_root()).resolve()
    result = analyze_agent_journal(repo_root, journal_path=args.journal)
    print_result(result, as_json=args.json)
    return 0 if result.passed else 1


if __name__ == "__main__":
    raise SystemExit(main())
