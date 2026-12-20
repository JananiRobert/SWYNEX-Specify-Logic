# SWYNEX — Task 01: Specify Logic

**Project:** Simulated Digital Controller  
**Task:** 01 — Specify Logic

## Deliverables
- Complete 16-row truth table: `data/output/truth-table.csv`
- Preserved supplied inputs: `data/input/`
- Processed practice results: `data/output/practice-results.csv`
- Validation outcomes and evidence: `validation/`
- Logic expression, assumptions, decisions and limitations: `docs/logic-specification.md`
- Supplied task references: `docs/reference/` (Task Brief, Learning Guide and Submission Checklist)
- Reproducible validator: `src/run_validation.py`

## Logic
`output = (~reset) & enable & input_a & input_b`

## Run
Requires Python 3.8+ (standard library only).

```bash
python src/run_validation.py
```

The script verifies all 16 supplied practice rows and runs three extra validation scenarios. It returns a non-zero exit code if a mismatch occurs.

## Repository structure
```text
SWYNEX-Specify-Logic/
├── README.md
├── docs/
│   ├── logic-specification.md
│   └── reference/
│       ├── task-brief.pdf
│       ├── learning-guide.pdf
│       └── submission-checklist.pdf
├── data/
│   ├── input/
│   │   ├── practice-data.csv
│   │   ├── data-dictionary.csv
│   │   └── validation-template.csv
│   └── output/
│       ├── truth-table.csv
│       └── practice-results.csv
├── src/
│   └── run_validation.py
└── validation/
    ├── validation-results.csv
    └── evidence/
        └── validation-log.txt
```

## Notes
All supplied source files are retained separately from generated outputs. The dataset is synthetic. Missing values are rejected, not imputed. The supplied task does not define a clock, so the specification does not invent a clock edge or synchronous/asynchronous reset implementation. No personal/student details are included in this repository; those are kept only in the separate report document.
