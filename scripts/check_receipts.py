#!/usr/bin/env python3
"""Check job skills and receipts. Does not call treg."""

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
EMAIL = re.compile(r"[A-Za-z0-9._%+\-]+@[A-Za-z0-9.\-]+\.[A-Za-z]{2,}")
SECRET = re.compile(r"trg_live_|sk_live_|sk_test_|AKIA[0-9A-Z]{16}|xox[baprs]-")
CALL_ID = re.compile(r"^[0-9a-f]{32}$")
FORBIDDEN_KEYS = {"email", "phone", "phone_number", "raw", "credits_remaining"}

errors = []


def fail(message):
    errors.append(message)


def walk(value):
    if isinstance(value, dict):
        for key, item in value.items():
            if key.lower() in FORBIDDEN_KEYS:
                fail(f"forbidden key {key}")
            walk(item)
    elif isinstance(value, list):
        for item in value:
            walk(item)


def main():
    jobs = sorted(path for path in (ROOT / "jobs").iterdir() if path.is_dir())
    if not jobs:
        fail("no jobs")
    total = 0
    seen = set()
    for job in jobs:
        skill_path = job / "SKILL.md"
        receipt_path = job / "receipt.json"
        if not skill_path.is_file():
            fail(f"{job.name}: missing SKILL.md")
            continue
        skill = skill_path.read_text()
        if not skill.startswith("---\n"):
            fail(f"{job.name}: SKILL.md missing frontmatter")
        else:
            frontmatter = skill.split("---", 2)[1]
            name = re.search(r"^name:\s*(\S+)\s*$", frontmatter, re.M)
            if name is None or name.group(1) != job.name:
                fail(f"{job.name}: frontmatter name must be the folder name")
            if not re.search(r"^description:\s*\S", frontmatter, re.M):
                fail(f"{job.name}: missing description")
        if not receipt_path.is_file():
            fail(f"{job.name}: missing receipt.json")
            continue
        receipt_text = receipt_path.read_text()
        receipt = json.loads(receipt_text)
        if receipt.get("job") != job.name:
            fail(f"{job.name}: receipt job does not match the folder")
        if not receipt.get("tool_id"):
            fail(f"{job.name}: missing tool_id")
        calls = receipt.get("calls")
        if not isinstance(calls, list) or not calls:
            fail(f"{job.name}: calls must be a non-empty list")
            calls = []
        for call in calls:
            for key in ("ran_at", "call_id", "http_status", "charged_micro", "outcome", "request"):
                if key not in call:
                    fail(f"{job.name}: call missing {key}")
            call_id = call.get("call_id")
            if not isinstance(call_id, str) or CALL_ID.fullmatch(call_id) is None:
                fail(f"{job.name}: bad call_id {call_id!r}")
            elif call_id in seen:
                fail(f"duplicate call_id {call_id}")
            else:
                seen.add(call_id)
            charged = call.get("charged_micro")
            if not isinstance(charged, int) or charged < 0:
                fail(f"{job.name}: charged_micro must be a non-negative integer")
            else:
                total += charged
            if call.get("outcome") not in {"hit", "miss"}:
                fail(f"{job.name}: outcome must be hit or miss")
        blob = skill + "\n" + receipt_text
        if EMAIL.search(blob):
            fail(f"{job.name}: email address in the job files")
        if SECRET.search(blob):
            fail(f"{job.name}: secret-shaped string in the job files")
        walk(receipt)

    costs = (ROOT / "COSTS.md").read_text()
    marker = re.search(r"total-micro:\s*(\d+)", costs)
    if marker is None or int(marker.group(1)) != total:
        found = marker.group(1) if marker else "missing"
        fail(f"COSTS.md total-micro is {found}, receipts sum to {total}")

    if errors:
        print("\n".join(errors))
        return 1
    print(f"ok {len(jobs)} jobs, {len(seen)} calls, {total} micro-USD")
    return 0


if __name__ == "__main__":
    sys.exit(main())
