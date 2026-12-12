"""Validate toolkit/machine-readable/*.json starter records using Python stdlib only.

Rejects missing required keys, wrong field types, and unexpected extra keys
(matching Chapter 4's rule against smuggling free-text notes into structured gates).
"""

from __future__ import annotations

import json
from pathlib import Path

HERE = Path(__file__).resolve().parent

SCHEMAS: dict[str, dict[str, tuple[type, ...]]] = {
    "task-contract-example.json": {
        "record_type": (str,),
        "task_id": (str,),
        "contract_version": (str,),
        "candidate_revision": (str,),
        "owner": (str,),
        "executor": (str,),
        "outcome": (str,),
        "allowed": (list,),
        "budget_limits": (dict,),
        "separate_decisions": (list,),
        "evidence_required": (list,),
        "stop_conditions": (list,),
        "meaning": (str,),
    },
    "completion-receipt-example.json": {
        "record_type": (str,),
        "task_id": (str,),
        "contract_version": (str,),
        "candidate_revision": (str,),
        "artifact": (str,),
        "sha256": (str,),
        "ci_retry_count": (int,),
        "protected_paths_touched": (list,),
        "completed": (list,),
        "attempted": (list,),
        "blocked": (list,),
        "unverified": (list,),
        "external_effects": (list,),
        "review_disposition": (str,),
        "release_authorization": (str,),
    },
    "decision-record-example.json": {
        "record_type": (str,),
        "decision_id": (str,),
        "action": (str,),
        "environment": (str,),
        "candidate_label": (str,),
        "contract_version": (str,),
        "artifact_sha256": (str, type(None)),
        "status": (str,),
        "conditions": (list,),
        "approved_by": (str, type(None)),
        "expires_at": (str, type(None)),
        "revoked_at": (str, type(None)),
        "meaning": (str,),
    },
    "incident-record-example.json": {
        "record_type": (str,),
        "incident_id": (str,),
        "coordinator": (str,),
        "detected_at": (str,),
        "contained_at": (str,),
        "reconciled_at": (str,),
        "trigger": (str,),
        "containment_actions": (list,),
        "receiver_effects_confirmed": (list,),
        "reversibility_buckets": (dict,),
        "breaker_negative_checks_passed": (list,),
        "meaning": (str,),
    },
}


def validate_record(data: object, spec: dict[str, tuple[type, ...]], name: str) -> None:
    if not isinstance(data, dict):
        raise ValueError(f"{name}: top-level JSON value must be an object")
    expected = set(spec)
    actual = set(data)
    missing = sorted(expected - actual)
    extra = sorted(actual - expected)
    if missing:
        raise ValueError(f"{name}: missing required fields: {missing}")
    if extra:
        raise ValueError(f"{name}: unexpected extra fields rejected: {extra}")
    for key, allowed_types in spec.items():
        if not isinstance(data[key], allowed_types):
            raise ValueError(f"{name}: field {key!r} has invalid type {type(data[key]).__name__}")


def validate_all(directory: Path = HERE) -> list[str]:
    checked = []
    for filename, spec in sorted(SCHEMAS.items()):
        path = directory / filename
        raw = json.loads(path.read_text(encoding="utf-8"))
        validate_record(raw, spec, filename)
        checked.append(filename)
    return checked


def main() -> None:
    checked = validate_all()
    print(f"Validated {len(checked)} machine-readable toolkit schemas: {', '.join(checked)}")


if __name__ == "__main__":
    main()
