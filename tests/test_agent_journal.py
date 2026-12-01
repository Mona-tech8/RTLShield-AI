"""Unit and repository tests for scripts/analyze_agent_journal.py."""

from __future__ import annotations

import json
from pathlib import Path

from analyze_agent_journal import analyze_agent_journal


def test_real_agent_journal_passes(repo_root: Path) -> None:
    res = analyze_agent_journal(repo_root)
    assert res.passed, res.errors
    assert res.metrics["total_records"] == 157
    assert res.metrics["event_counts"] == {"send": 149, "join": 8}
    assert res.metrics["paired_replies"] == res.metrics["total_replies_with_ref"]
    assert set(res.metrics["sender_counts"].keys()) == {
        "master",
        "researcher",
        "writer",
        "detector",
        "fixer",
    }


def test_synthetic_valid_journal_passes(tmp_path: Path) -> None:
    agents = ["master", "researcher", "writer", "detector", "fixer"]
    rows = []
    for idx, name in enumerate(agents, start=1):
        rows.append(
            json.dumps(
                {
                    "t": 1000.0 + idx,
                    "event": "send",
                    "sender": name,
                    "to": "master" if name != "master" else "detector",
                    "kind": "task" if name == "master" else "reply",
                    "id": f"m{idx}",
                    "reply_to": "m1" if name != "master" else None,
                    "content": "ok",
                }
            )
        )
    journal = tmp_path / "journal.jsonl"
    journal.write_text("\n".join(rows) + "\n", encoding="utf-8")

    res = analyze_agent_journal(tmp_path, journal_path=journal)
    assert res.passed, res.errors
    assert res.metrics["total_records"] == 5


def test_negative_malformed_and_unknown_agent_journal(tmp_path: Path) -> None:
    journal = tmp_path / "journal.jsonl"
    journal.write_text(
        "{not valid json}\n"
        + json.dumps({"t": 10.0, "event": "send", "sender": "rogue", "to": "master", "kind": "task", "id": "x1"})
        + "\n",
        encoding="utf-8",
    )
    res = analyze_agent_journal(tmp_path, journal_path=journal)
    assert not res.passed
    joined = "\n".join(res.errors)
    assert "Invalid JSON" in joined
    assert "Unknown sender 'rogue'" in joined
    assert "0 sent messages" in joined
