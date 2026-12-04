# Python Conditions & Loops Assessment

## 1. Project Title and Overview
**Python Conditions & Loops Assessment** contains two beginner-friendly console programs that practise core Python control flow:

| Program | Topic |
|---|---|
| `student_scholarship_system.py` | Conditional statements (`if`, `elif`, `else`) |
| `pharmacy_inventory_system.py` | Loops (`for`, `range()`, counters, accumulators) |

## 2. Description of Both Programs

### Task 1: Student Scholarship Eligibility System
Asks for the student's name, marks (%), attendance (%) and monthly family income, validates every value, then checks eligibility:
- Marks ≥ 80%
- Attendance ≥ 85%
- Monthly income ≤ Rs. 50,000

If eligible: marks ≥ 90% gives a **Full Scholarship**, marks 80-89% gives a **Partial Scholarship**.
If not eligible, **every** failed rule is listed as a reason. A full evaluation report is printed at the end.

### Task 2: Smart Pharmacy Inventory and Sales System
Asks how many medicines to process, then a `for` loop handles each one:
- Reads name, stock, price per unit and quantity sold
- Rejects a quantity sold that is more than the stock
- Calculates sale amount and remaining stock
- Shows a **low-stock warning** if remaining stock is below 10
- Adds each sale to a **total revenue accumulator** and counts medicines needing restock

The final report shows medicines processed, total revenue and medicines needing restock (with their names).

## 3. Python Concepts Used
- Variables and constants (`MIN_MARKS`, `LOW_STOCK_LIMIT`, ...)
- `input()` and `print()` with f-string formatting
- Arithmetic operators (`*`, `-`, `+=`)
- Comparison and logical operators
- Conditional statements: `if`, `elif`, `else`
- `for` loop with `range()`
- `while` loops for re-asking invalid input
- Counter and accumulator variables
- Lists (reasons, restock names)
- Functions (`get_number`, `get_int`, ...) and `if __name__ == "__main__"`
- Exception handling: `try` / `except ValueError`
- Input validation

## 4. How to Run
Requires Python 3.6 or later.

```bash
git clone https://github.com/komalaslam02/python-conditions-loops-assessment.git
cd python-conditions-loops-assessment

python student_scholarship_system.py
python pharmacy_inventory_system.py
```
(Use `python3` instead of `python` on Linux/macOS.)

## 5. Sample Input and Output

### Program 1: Scholarship (eligible, partial)
```
Enter student name: Bilal Ahmed
Enter marks (%) [0-100]: 84.5
Enter attendance (%) [0-100]: 88
Enter monthly family income (Rs.): 45000

==================================================
        SCHOLARSHIP EVALUATION REPORT
==================================================
Student Name      : Bilal Ahmed
Marks             : 84.5%
Attendance        : 88.0%
Monthly Income    : Rs. 45,000
--------------------------------------------------
Status            : ELIGIBLE
Scholarship       : Partial Scholarship
==================================================
```

### Program 1: Scholarship (not eligible)
```
Enter student name: Sara Malik
Enter marks (%) [0-100]: 72
Enter attendance (%) [0-100]: 70
Enter monthly family income (Rs.): 80000
...
Status            : NOT ELIGIBLE
Scholarship       : None
Reason(s):
  1. Marks 72.0% are below the required 80%.
  2. Attendance 70.0% is below the required 85%.
  3. Family income Rs. 80,000 is above the limit of Rs. 50,000.
```

### Program 2: Pharmacy
```
How many medicines do you want to process? 3

--- Medicine 1 of 3 ---
Medicine name: Panadol
Stock available: 100
Price per unit (Rs.): 5
Quantity sold: 30
Sale amount     : Rs. 150.00
Remaining stock : 70

--- Medicine 2 of 3 ---
Medicine name: Amoxil
Stock available: 20
Price per unit (Rs.): 120.5
Quantity sold: 15
Sale amount     : Rs. 1,807.50
Remaining stock : 5
WARNING: Low stock for Amoxil! Restock needed.

--- Medicine 3 of 3 ---
Medicine name: Brufen
Stock available: 50
Price per unit (Rs.): 8
Quantity sold: 10
Sale amount     : Rs. 80.00
Remaining stock : 40

==================================================
              FINAL DAILY REPORT
==================================================
Medicines processed       : 3
Total revenue             : Rs. 2,037.50
Medicines needing restock : 1
Restock list              : Amoxil
==================================================
```

## 6. Unit Cases & Test Case along with Test Result

### Program 1: `student_scholarship_system.py`

| # | Test Case | Input (name, marks, attendance, income) | Expected | Actual | Result |
|---|---|---|---|---|---|
| 1 | Full scholarship | Ayesha Khan, 95, 92, 30000 | ELIGIBLE, Full | ELIGIBLE, Full Scholarship | Pass |
| 2 | Partial scholarship | Bilal Ahmed, 84.5, 88, 45000 | ELIGIBLE, Partial | ELIGIBLE, Partial Scholarship | Pass |
| 3 | All rules failed | Sara Malik, 72, 70, 80000 | NOT ELIGIBLE, 3 reasons | NOT ELIGIBLE, 3 reasons | Pass |
| 4 | Only attendance low | Usman Ali, 85, 80, 50000 | NOT ELIGIBLE, attendance reason | NOT ELIGIBLE, attendance reason | Pass |
| 5 | Boundary values | Zain, 80, 85, 50000 | ELIGIBLE, Partial | ELIGIBLE, Partial Scholarship | Pass |
| 6 | Empty name | (blank) then Hina | Re-ask name | "name cannot be empty" | Pass |
| 7 | Marks above 100 | 150 | Re-ask marks | "cannot be more than 100" | Pass |
| 8 | Non-numeric marks | abc | Re-ask marks | "enter a valid number" | Pass |
| 9 | Negative marks | -5 | Re-ask marks | "cannot be less than 0" | Pass |
| 10 | Negative income | -100 | Re-ask income | "cannot be less than 0" | Pass |

### Program 2: `pharmacy_inventory_system.py`

| # | Test Case | Input | Expected | Actual | Result |
|---|---|---|---|---|---|
| 1 | Normal sales, one low stock | 3 medicines (Panadol, Amoxil, Brufen) | Revenue 2,037.50; 1 restock | Revenue Rs. 2,037.50; 1 restock | Pass |
| 2 | Quantity above stock | Insulin stock 12, sold 20 then 5 | Error, re-ask, then accept | "only 12 units in stock" then accepted | Pass |
| 3 | Stock sold out | Disprin stock 10, sold 10 | Remaining 0, warning | Remaining 0 with warning | Pass |
| 4 | Two restocks, revenue total | Insulin + Disprin | Revenue 2,280.00; 2 restock | Rs. 2,280.00; 2 restock | Pass |
| 5 | Empty medicine name | (blank) | Re-ask name | "field cannot be empty" | Pass |
| 6 | Zero / non-numeric / negative count | 0, abc, -2 | Re-ask count | Errors shown, then 1 accepted | Pass |
| 7 | Negative stock | -5 | Re-ask stock | "must be at least 0" | Pass |
| 8 | Non-numeric price | x | Re-ask price | "enter a valid number" | Pass |

**Overall result: all 18 test cases passed.**

## 7. Author Details
- **Name:** Komal Aslam
- **Git UserName:** komalaslam02
- **Email:** komalaslamdev@gmail.com
