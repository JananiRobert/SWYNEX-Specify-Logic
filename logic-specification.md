# Logic specification — Task 01: Specify Logic

## Objective
Specify the behavior of the supplied simulated digital controller using the provided synthetic practice dataset. The required Task 01 output is a truth table plus documented clock/reset assumptions and validation evidence.

## Derived Boolean function
`output = (~reset) & enable & input_a & input_b`

The output is 1 only when reset=0, enable=1, input_a=1 and input_b=1. In every other valid binary combination, output is 0.

## Truth table
See `data/output/truth-table.csv` for all 16 combinations of the four single-bit inputs. The supplied dataset contains the same 16 combinations and its `expected_output` values agree with the derived expression.

## Assumptions and decisions
- `reset` is interpreted as active-high because every supplied row with reset=1 has expected_output=0.
- Reset has dominant priority: when reset=1, output is forced to 0 regardless of enable or data inputs.
- `enable` is active-high: when enable=0, output is 0.
- `input_a` and `input_b` are single-bit binary inputs; only 0 and 1 are valid.
- The supplied interface has no clock field and the observed behavior is fully described by the four input bits. Therefore this Task 01 specification is combinational and has no internal state or clock dependency. If later integrated into a clocked design, the system-level sampling edge and whether reset is synchronous or asynchronous must be specified by the integration requirement; they cannot be inferred from this dataset.
- Missing values are rejected and are not silently replaced. Values outside {0,1} are rejected.

## Validation
Run `python src/run_validation.py` from the repository root. It checks all 16 supplied records and executes three additional scenarios: a normal valid input, a missing input, and a non-binary constraint violation. Results are written to `data/output/practice-results.csv`, `validation/validation-results.csv`, and `validation/evidence/validation-log.txt`.

## Limitations
- This is a simulated/fictitious practice case, not a real client system.
- The input data does not define a clock, timing constraints, reset release behavior, metastability handling, or physical implementation.
- Task 01 is logic specification and validation. RTL coding and HDL simulation belong to later tasks in the internship sequence.
