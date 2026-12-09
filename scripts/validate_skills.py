#!/usr/bin/env python3
"""Validate this repository's skill packaging and eval references (stdlib only)."""

import json
from pathlib import Path
import re
import sys
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parents[1]


def validate():
    errors = []
    skills = sorted((ROOT / "skills").glob("*/SKILL.md"))
    if not skills:
        errors.append("No skills found")
    for entry in skills:
        text = entry.read_text()
        header = re.match(r"\A---\n(.*?)\n---\n", text, re.S)
        metadata = {}
        if header:
            for line in header.group(1).splitlines():
                key, separator, value = line.partition(":")
                if separator:
                    metadata[key] = value.strip()
        else:
            errors.append(f"{entry.relative_to(ROOT)}: missing frontmatter")
        if metadata.get("name") != entry.parent.name:
            errors.append(f"{entry}: name must match directory")
        if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", metadata.get("name", "")):
            errors.append(f"{entry}: invalid skill name")
        if not metadata.get("description"):
            errors.append(f"{entry}: missing description")
        if len(text.splitlines()) > 500:
            errors.append(f"{entry}: move long reference material out of SKILL.md")
        eval_path = entry.parent / "evals/evals.json"
        try:
            data = json.loads(eval_path.read_text())
            if data["skill_name"] != metadata.get("name"):
                errors.append(f"{eval_path}: skill_name mismatch")
            seen = set()
            if not data["evals"]:
                errors.append(f"{eval_path}: no eval cases")
            for case in data["evals"]:
                if not isinstance(case["id"], int) or case["id"] in seen:
                    errors.append(f"{eval_path}: invalid or duplicate eval id")
                seen.add(case["id"])
                for field in ("prompt", "expected_output"):
                    if not isinstance(case[field], str) or not case[field].strip():
                        errors.append(f"{eval_path}: empty {field}")
                if not case.get("expectations"):
                    errors.append(f"{eval_path}: missing expectations")
                for fixture in case.get("files", []):
                    target = (entry.parent / fixture).resolve()
                    if not target.is_relative_to(entry.parent.resolve()) or not target.is_file():
                        errors.append(f"{eval_path}: missing or escaping fixture {fixture}")
        except (OSError, ValueError, KeyError, TypeError) as exc:
            errors.append(f"{eval_path}: {exc}")
        trigger_path = entry.parent / "evals/trigger-cases.json"
        if trigger_path.exists():
            try:
                cases = json.loads(trigger_path.read_text())
                if not cases or not all(
                    isinstance(case.get("query"), str) and case["query"].strip()
                    and isinstance(case.get("should_trigger"), bool) for case in cases
                ):
                    errors.append(f"{trigger_path}: invalid trigger cases")
            except (ValueError, TypeError, AttributeError) as exc:
                errors.append(f"{trigger_path}: {exc}")
    documents = [ROOT / "README.md", *sorted((ROOT / "docs").rglob("*.md"))]
    documents += sorted((ROOT / "skills").rglob("*.md"))
    for document in documents:
        for link in re.findall(r"\[[^\]]*\]\(([^)]+)\)", document.read_text()):
            if re.match(r"[a-zA-Z][a-zA-Z0-9+.-]*:", link) or link.startswith("#"):
                continue
            target = (document.parent / unquote(link.split("#")[0])).resolve()
            if not target.is_relative_to(ROOT) or not target.exists():
                errors.append(f"{document.relative_to(ROOT)}: broken local link {link}")
    if errors:
        print("\n".join(errors), file=sys.stderr)
        return 1
    print(f"Validated {len(skills)} skill(s): metadata, links, evals, fixtures, trigger cases")
    return 0


if __name__ == "__main__":
    raise SystemExit(validate())
