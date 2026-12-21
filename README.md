# SWYNEX-Write-Verilog
Swynex VLSI Internship Task 02 – Synthesizable Verilog Logic Design, Python-based Validation, Input Verification, and Documentation.
# Swynex VLSI Internship – Task 02
## Synthesizable Verilog Logic Design

### Project Overview
This project implements a simple digital controller using synthesizable Verilog HDL. The design uses combinational logic to generate an output based on reset, enable, and two input signals.

### Logic Equation
```text
y = ~reset & enable & input_a & input_b
```

### Truth Table

| reset | enable | input_a | input_b | y |
|---|---|---|---|---|
| 0 | 0 | 0 | 0 | 0 |
| 0 | 1 | 1 | 1 | 1 |
| 1 | X | X | X | 0 |
| 0 | 1 | 0 | 1 | 0 |
| 0 | 1 | 1 | 0 | 0 |

`X` represents either 0 or 1.

### Verilog Implementation
The design is implemented in `digital_controller.v`.

- Reset is active HIGH.
- Enable must be HIGH.
- Both inputs must be HIGH to produce output HIGH.
- When reset is HIGH, output is forced LOW.

### Tools Used
- GVim – Verilog code editing
- QuestaSim – Verilog compilation
- Python – Logic and input validation

### Project Files
- `digital_controller.v` – Verilog source code
- `practice-data.csv` – Supplied practice input data
- `assumptions.txt` – Design assumptions and limitations
- `validate_logic.py` – Python validation script
- `practice-results.csv` – Validation results for practice records
- `validation-results.txt` – Additional validation case results
- `evidence/` – Validation evidence screenshot

### Validation
The design logic was checked using Python validation.

| Test Case | Description | Expected Result |
|---|---|---|
| V01 | Normal valid inputs | 1 |
| V02 | Missing input | INVALID |
| V03 | Constraint violation (input = 2) | INVALID |

All 16 supplied practice records and the three additional validation cases passed.

**Note:** Python validation checks the logic and input constraints. QuestaSim compilation was completed successfully. Signal-level simulation is not included in this task.

### Learning Outcome
- Understanding combinational logic.
- Implementing synthesizable Verilog.
- Writing and interpreting truth tables.
- Performing logic and input validation.
- Organizing a VLSI project for GitHub submission.

---
**Swynex VLSI Internship – Task 02**
