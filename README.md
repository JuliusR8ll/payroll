# Employee Payroll Calculator

Simple payroll calculator to run in your terminal.

---

## 🚀 How to Run

### 1️⃣ Complete Demo - 15 Employees
```bash
python main.py
```
**Output:** Complete payslips for 15 employees + statistics

---

### 2️⃣ Single Employee Example
```bash
python main.py --single
```
**Output:** View a single employee's payslip

---

### 3️⃣ Custom Employee (Create Your Own)
```bash
python main.py --custom
```
1. Open the `main.py` file
2. Edit your details in lines 58-66:
   - Change the name
   - Select employee type (FULL_TIME, PART_TIME, CONTRACTOR)
   - Enter salary/rate
   - Union member: True/False
   - Retirement: True/False
3. Then run: `python main.py --custom`

---

### 4️⃣ View Help
```bash
python main.py --help
```

---

## 📁 Files

| File | Description |
|------|---------|
| `main.py` | Main program with examples |
| `models.py` | Employee and PaySlip data models |
| `calculator.py` | Salary calculation logic |
| `config.py` | Tax rates and deduction amounts |
| `validators.py` | Input validation |
| `exceptions.py` | Error handling |

---

## 📊 Employee Types

### FULL_TIME
- **Pay:** Fixed monthly salary
- **Deductions:** Health Insurance ($150) + optional retirement (5%) + optional union dues ($50)
- **Example:** `Employee(1, "Name", EmployeeType.FULL_TIME, 5000.00, True, True)`

### PART_TIME
- **Pay:** Hourly rate × hours worked (maximum 120 hours/month)
- **Deductions:** Optional retirement (5%) + optional union dues ($50)
- **Example:** `Employee(2, "Name", EmployeeType.PART_TIME, 35.00, False, True)` with 80 hours

### CONTRACTOR
- **Pay:** Daily rate × days worked
- **Deductions:** Optional retirement (5%) + optional union dues ($50)
- **Example:** `Employee(3, "Name", EmployeeType.CONTRACTOR, 250.00, True, False)` with 20 days

---

## 💰 Tax Brackets (Progressive)

| Income Range | Tax Rate |
|--------------|----------|
| $0 - $1,000 | 0% (no tax) |
| $1,001 - $3,000 | 10% |
| $3,001 - $5,000 | 20% |
| Above $5,000 | 30% |

**Example:**
- $6,000 salary:
  - First $1,000 → 0% = $0
  - Next $2,000 → 10% = $200
  - Next $2,000 → 20% = $400
  - Last $1,000 → 30% = $300
  - **Total Tax = $900**

---

## 📝 Quick Examples

### Example 1: FULL_TIME Employee
```python
from models import Employee, EmployeeType
from calculator import PayrollProcessor

emp = Employee(1, "Aryan Raj", EmployeeType.FULL_TIME, 5000.00, True, True)
processor = PayrollProcessor()
payslip = processor.generate_payslip(emp, 0)
print(payslip)
```

### Example 2: PART_TIME Employee
```python
emp = Employee(2, "Priya Sharma", EmployeeType.PART_TIME, 35.00, False, True)
payslip = processor.generate_payslip(emp, 80)  # 80 hours worked
print(payslip)
```

### Example 3: CONTRACTOR
```python
emp = Employee(3, "Amit Singh", EmployeeType.CONTRACTOR, 250.00, True, False)
payslip = processor.generate_payslip(emp, 20)  # 20 days worked
print(payslip)
```

---

## ✅ Features

✓ Progressive tax calculation (0%, 10%, 20%, 30%)
✓ Multiple deduction types
✓ Three employee types
✓ Input validation
✓ Error handling
✓ Clean code (SOLID principles)
✓ Simple terminal commands

---

## 🎯 Terminal Commands Summary

```bash
# Complete demo
python main.py

# Single employee
python main.py --single

# Custom employee (edit main.py first)
python main.py --custom

# Help
python main.py --help
```

---

**Ready to use! Just run:** `python main.py`
