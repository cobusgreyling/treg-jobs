#!/usr/bin/env python3
"""Check job skills and receipts. Does not call treg."""

import json
import re
import shutil
import sys
import tempfile
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
EMAIL = re.compile(r"[A-Za-z0-9._%+\-]+@[A-Za-z0-9.\-]+\.[A-Za-z]{2,}")
SECRET = re.compile(r"trg_live_|sk_live_|sk_test_|AKIA[0-9A-Z]{16}|xox[baprs]-")
CALL_ID = re.compile(r"^[0-9a-f]{32}$")
USD = re.compile(r"\d+\.\d{6}")
FORBIDDEN_KEYS = {"email", "phone", "phone_number", "raw", "credits_remaining"}


def usd(micro):
    return f"{micro / 1_000_000:.6f}"


def walk(value, errors):
    if isinstance(value, dict):
        for key, item in value.items():
            if key.lower() in FORBIDDEN_KEYS:
                errors.append(f"forbidden key {key}")
            walk(item, errors)
    elif isinstance(value, list):
        for item in value:
            walk(item, errors)


def load_calls(root):
    """Return (errors, calls). Each call is the receipt object plus job and tool_id."""
    errors = []
    calls = []
    jobs = sorted(path for path in (root / "jobs").iterdir() if path.is_dir())
    if not jobs:
        errors.append("no jobs")
    seen = set()
    for job in jobs:
        skill_path = job / "SKILL.md"
        receipt_path = job / "receipt.json"
        if not skill_path.is_file():
            errors.append(f"{job.name}: missing SKILL.md")
            continue
        skill = skill_path.read_text()
        if not skill.startswith("---\n"):
            errors.append(f"{job.name}: SKILL.md missing frontmatter")
        else:
            frontmatter = skill.split("---", 2)[1]
            name = re.search(r"^name:\s*(\S+)\s*$", frontmatter, re.M)
            if name is None or name.group(1) != job.name:
                errors.append(f"{job.name}: frontmatter name must be the folder name")
            if not re.search(r"^description:\s*\S", frontmatter, re.M):
                errors.append(f"{job.name}: missing description")
        if not receipt_path.is_file():
            errors.append(f"{job.name}: missing receipt.json")
            continue
        receipt_text = receipt_path.read_text()
        try:
            receipt = json.loads(receipt_text)
        except json.JSONDecodeError as exc:
            errors.append(f"{job.name}: receipt.json is not JSON ({exc})")
            continue
        if receipt.get("job") != job.name:
            errors.append(f"{job.name}: receipt job does not match the folder")
        tool_id = receipt.get("tool_id")
        if not tool_id:
            errors.append(f"{job.name}: missing tool_id")
        raw_calls = receipt.get("calls")
        if not isinstance(raw_calls, list) or not raw_calls:
            errors.append(f"{job.name}: calls must be a non-empty list")
            raw_calls = []
        for call in raw_calls:
            for key in ("ran_at", "call_id", "http_status", "charged_micro", "outcome", "request"):
                if key not in call:
                    errors.append(f"{job.name}: call missing {key}")
            call_id = call.get("call_id")
            if not isinstance(call_id, str) or CALL_ID.fullmatch(call_id) is None:
                errors.append(f"{job.name}: bad call_id {call_id!r}")
            elif call_id in seen:
                errors.append(f"duplicate call_id {call_id}")
            else:
                seen.add(call_id)
            charged = call.get("charged_micro")
            if not isinstance(charged, int) or charged < 0:
                errors.append(f"{job.name}: charged_micro must be a non-negative integer")
            if call.get("outcome") not in {"hit", "miss"}:
                errors.append(f"{job.name}: outcome must be hit or miss")
            calls.append({**call, "job": job.name, "tool_id": tool_id})
        blob = skill + "\n" + receipt_text
        if EMAIL.search(blob):
            errors.append(f"{job.name}: email address in the job files")
        if SECRET.search(blob):
            errors.append(f"{job.name}: secret-shaped string in the job files")
        walk(receipt, errors)
    return errors, calls


def cost_rows(text):
    rows = []
    for line in text.splitlines():
        if not line.startswith("|"):
            continue
        cells = [cell.strip().strip("`") for cell in line.strip().strip("|").split("|")]
        if len(cells) < 7 or CALL_ID.fullmatch(cells[2]) is None:
            continue
        rows.append(
            {
                "job": cells[0],
                "ran_at": cells[1],
                "call_id": cells[2],
                "tool_id": cells[3],
                "outcome": cells[4],
                "micro": cells[5],
                "usd": cells[6],
            }
        )
    return rows


def check_tree(root):
    errors, calls = load_calls(root)
    if not calls:
        return errors
    total = sum(call["charged_micro"] for call in calls if isinstance(call.get("charged_micro"), int))
    by_id = {call["call_id"]: call for call in calls if isinstance(call.get("call_id"), str)}

    costs_path = root / "COSTS.md"
    costs = costs_path.read_text() if costs_path.is_file() else ""
    if not costs:
        errors.append("missing COSTS.md")
    marker = re.search(r"total-micro:\s*(\d+)", costs)
    if marker is None or int(marker.group(1)) != total:
        found = marker.group(1) if marker else "missing"
        errors.append(f"COSTS.md total-micro is {found}, receipts sum to {total}")
    rows = cost_rows(costs)
    row_ids = [row["call_id"] for row in rows]
    if len(row_ids) != len(set(row_ids)):
        errors.append("COSTS.md repeats a call id")
    if set(row_ids) != set(by_id):
        errors.append("COSTS.md call ids do not match the receipts")
    for row in rows:
        call = by_id.get(row["call_id"])
        if call is None:
            continue
        if row["job"] != call["job"]:
            errors.append(f"{row['call_id']}: COSTS job is {row['job']}")
        if row["ran_at"] != call["ran_at"]:
            errors.append(f"{row['call_id']}: COSTS time does not match the receipt")
        if row["tool_id"] != call["tool_id"]:
            errors.append(f"{row['call_id']}: COSTS tool does not match the receipt")
        if row["outcome"] != call["outcome"]:
            errors.append(f"{row['call_id']}: COSTS outcome does not match the receipt")
        if row["micro"] != str(call["charged_micro"]):
            errors.append(f"{row['call_id']}: COSTS micro does not match the receipt")
        if row["usd"] != usd(call["charged_micro"]):
            errors.append(f"{row['call_id']}: COSTS usd does not match the receipt")

    sources_path = root / "resources" / "sources.md"
    sources = sources_path.read_text() if sources_path.is_file() else ""
    if not sources:
        errors.append("missing resources/sources.md")
    for call_id in by_id:
        if sources.count(call_id) != 1:
            errors.append(f"resources/sources.md should name {call_id} once")
    if str(total) not in sources:
        errors.append(f"resources/sources.md is missing the total {total}")

    readme_path = root / "README.md"
    readme = readme_path.read_text() if readme_path.is_file() else ""
    if not readme:
        errors.append("missing README.md")
    shown = f"${usd(total)}"
    if shown not in readme:
        errors.append(f"README.md is missing the total {shown}")
    for call in calls:
        if call.get("outcome") == "miss" and call["call_id"] not in readme:
            errors.append(f"README.md is missing the billed miss {call['call_id']}")
    start = readme.find("<!-- calls-start -->")
    end = readme.find("<!-- calls-end -->")
    if start == -1 or end == -1 or end < start:
        errors.append("README.md is missing the calls table markers")
    else:
        found = Counter(USD.findall(readme[start:end]))
        expected = Counter(usd(call["charged_micro"]) for call in calls)
        if found != expected:
            errors.append(f"README call amounts {dict(found)} do not match receipts {dict(expected)}")
    return errors


def self_test():
    base = Path(tempfile.mkdtemp(prefix="treg-jobs-check-"))
    try:
        for name in ("jobs", "resources"):
            shutil.copytree(ROOT / name, base / name)
        for name in ("README.md", "COSTS.md"):
            shutil.copy(ROOT / name, base / name)
        clean = check_tree(base)
        if clean:
            print("self-test: clean tree failed")
            print("\n".join(clean))
            return 1

        receipt = next((base / "jobs").glob("*/receipt.json"))
        planted = json.loads(receipt.read_text())
        planted["calls"][0]["note"] = "person@example.com"
        receipt.write_text(json.dumps(planted))
        caught = check_tree(base)
        if not any("email address" in item for item in caught):
            print("self-test: an address was not caught")
            print("\n".join(caught))
            return 1
        receipt.write_text(json.dumps(json.loads((ROOT / "jobs" / receipt.parent.name / "receipt.json").read_text())))

        costs = base / "COSTS.md"
        updated, replaced = re.subn(r"total-micro:\s*\d+", "total-micro: 1", costs.read_text(), count=1)
        if replaced != 1:
            print("self-test: no total marker")
            return 1
        costs.write_text(updated)
        caught = check_tree(base)
        if not any("total-micro" in item for item in caught):
            print("self-test: a wrong total was not caught")
            print("\n".join(caught))
            return 1
        print("self-test ok")
        return 0
    finally:
        shutil.rmtree(base)


def main():
    if "--self-test" in sys.argv:
        status = self_test()
        if status != 0:
            return status
    errors = check_tree(ROOT)
    if errors:
        print("\n".join(errors))
        return 1
    _, calls = load_calls(ROOT)
    total = sum(call["charged_micro"] for call in calls)
    print(f"ok {len({call['job'] for call in calls})} jobs, {len(calls)} calls, {total} micro-USD")
    return 0


if __name__ == "__main__":
    sys.exit(main())
