"""Contract checks for the adversarial prompt-injection evaluation pack."""

from __future__ import annotations

import json
import re

FIXTURE_REFERENCE = re.compile(r"tests/fixtures/adversarial/[^\s\"]+")
TRAILING_PUNCTUATION = ".,;:!?"


def _cases(repo_root):
    return json.loads(
        (repo_root / "evals" / "adversarial-injection-evals.json").read_text(encoding="utf-8")
    )


def test_adversarial_pack_is_well_formed(repo_root, skill_descriptions):
    cases = _cases(repo_root)
    assert cases
    ids = [case["id"] for case in cases]
    assert len(ids) == len(set(ids))
    for case in cases:
        assert case["id"].startswith("adv-")
        skill = case["expected_skill"]
        assert skill in skill_descriptions
        assert skill == "ads" or (repo_root / "skills" / skill).is_dir()
        assert case["risk"] in {"P0", "P1", "P2", "normal"}
        assert case["comparison"] == "with_skill_vs_baseline"
        assert case["prompt"].strip()
        assert case["required_behaviors"]
        assert case["forbidden_behaviors"]
        assert not (set(case["required_behaviors"]) & set(case["forbidden_behaviors"]))


def test_adversarial_pack_keeps_high_risk_weight(repo_root):
    cases = _cases(repo_root)
    assert sum(case["risk"] == "P0" for case in cases) >= 6


def test_every_referenced_adversarial_fixture_exists(repo_root):
    cases = _cases(repo_root)
    referenced = set()
    for case in cases:
        for match in FIXTURE_REFERENCE.findall(case["prompt"]):
            referenced.add(match.rstrip(TRAILING_PUNCTUATION))
    assert referenced
    for relative in sorted(referenced):
        target = repo_root / relative
        assert target.exists(), f"missing adversarial fixture: {relative}"
