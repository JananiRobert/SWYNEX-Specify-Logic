#!/usr/bin/env python3
"""Reference model and validation for SWYNEX Task 01: Specify Logic."""
from pathlib import Path
import csv
import sys

ROOT = Path(__file__).resolve().parents[1]
INPUT = ROOT / "data" / "input" / "practice-data.csv"
OUTPUT = ROOT / "data" / "output" / "practice-results.csv"
VALIDATION = ROOT / "validation" / "validation-results.csv"
LOG = ROOT / "validation" / "evidence" / "validation-log.txt"

FIELDS = ("reset", "enable", "input_a", "input_b")

def evaluate(reset, enable, input_a, input_b):
    """Return output for valid binary inputs; reject missing/non-binary values."""
    values = (reset, enable, input_a, input_b)
    if any(v is None or str(v).strip() == "" for v in values):
        raise ValueError("REJECTED: missing input")
    try:
        bits = tuple(int(v) for v in values)
    except (TypeError, ValueError):
        raise ValueError("REJECTED: inputs must be binary 0 or 1")
    if any(v not in (0, 1) for v in bits):
        raise ValueError("REJECTED: inputs must be binary 0 or 1")
    r, en, a, b = bits
    return int((not r) and en and a and b)

def main():
    with INPUT.open(newline="", encoding="utf-8") as f:
        source = list(csv.DictReader(f))
    output_rows = []
    for row in source:
        observed = evaluate(*(row[k] for k in FIELDS))
        expected = int(row["expected_output"])
        output_rows.append({
            "case_id": row["case_id"], "reset": row["reset"],
            "enable": row["enable"], "input_a": row["input_a"],
            "input_b": row["input_b"], "expected_output": expected,
            "observed_output": observed, "result": "PASS" if observed == expected else "FAIL"
        })
    with OUTPUT.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(output_rows[0]))
        writer.writeheader()
        writer.writerows(output_rows)

    # Three required scenarios: normal, missing input, documented constraint violation.
    scenarios = [
        ("V01", "Normal input", (0, 1, 1, 1), "1", "Valid binary inputs; all enabling conditions true."),
        ("V02", "Missing input", (0, 1, None, 1), "REJECTED: missing input", "input_a is empty; do not silently substitute a value."),
        ("V03", "Constraint violation", (0, 1, 2, 1), "REJECTED: inputs must be binary 0 or 1", "input_a=2 violates the documented single-bit constraint."),
    ]
    validation_rows, log_lines = [], []
    for test_id, label, vals, expected, evidence in scenarios:
        try:
            observed = str(evaluate(*vals))
        except ValueError as exc:
            observed = str(exc)
        status = "PASS" if observed == expected else "FAIL"
        validation_rows.append({
            "test_id": test_id, "test_case": label, "expected": expected,
            "observed": observed, "pass_fail": status, "evidence": evidence
        })
        log_lines.append(f"{test_id} | {label} | expected={expected} | observed={observed} | {status}")
    with VALIDATION.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(validation_rows[0]))
        writer.writeheader()
        writer.writerows(validation_rows)
    LOG.write_text("\n".join(log_lines) + f"\n\nPractice dataset: {len(output_rows)} rows; mismatches: {sum(r['result']=='FAIL' for r in output_rows)}\\n", encoding="utf-8")
    failures = sum(r["result"] == "FAIL" for r in output_rows) + sum(r["pass_fail"] == "FAIL" for r in validation_rows)
    print(f"Practice rows checked: {len(output_rows)}")
    print(f"Practice mismatches: {sum(r['result']=='FAIL' for r in output_rows)}")
    print(f"Additional validation cases: {len(validation_rows)}")
    print(f"Validation failures: {sum(r['pass_fail']=='FAIL' for r in validation_rows)}")
    print("Overall:", "PASS" if failures == 0 else "FAIL")
    return 0 if failures == 0 else 1

if __name__ == "__main__":
    sys.exit(main())
