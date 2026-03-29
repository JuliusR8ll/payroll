"""Employee Payroll Calculator

Commands:
    python main.py           - Complete demo (15 employees)
    python main.py --single  - Single employee example
    python main.py --custom  - Custom employee (edit values first)
    python main.py --help    - Show help
"""

import sys
from models import Employee, EmployeeType
from calculator import PayrollProcessor


def example_single_employee():
    """Single employee example."""
    print("\n" + "="*70)
    print("SINGLE EMPLOYEE EXAMPLE")
    print("="*70)
    
    employee = Employee(
        id=1,
        name="Rahul Kumar",
        employee_type=EmployeeType.FULL_TIME,
        pay_rate=5000.00,
        is_union_member=True,
        has_retirement=True
    )
    
    processor = PayrollProcessor()
    payslip = processor.generate_payslip(employee, 0)
    print(payslip)


def example_custom_employee():
    """Custom employee example. Edit values below."""
    print("\n" + "="*70)
    print("CUSTOM EMPLOYEE EXAMPLE")
    print("="*70)
    print("Edit values in main.py to test different scenarios\n")
    
    employee = Employee(
        id=999,
        name="Your Name",
        employee_type=EmployeeType.FULL_TIME,
        pay_rate=6000.00,
        is_union_member=True,
        has_retirement=True
    )
    hours_or_days = 0
    
    processor = PayrollProcessor()
    payslip = processor.generate_payslip(employee, hours_or_days)
    print(payslip)


def create_demo_employees():
    """Create 15 test employees."""
    return [
        (Employee(101, "Alice Johnson", EmployeeType.FULL_TIME, 6000.00, True, True), 0),
        (Employee(102, "Bob Martinez", EmployeeType.FULL_TIME, 4500.00, False, False), 0),
        (Employee(103, "Carol White", EmployeeType.FULL_TIME, 3000.00, False, True), 0),
        (Employee(104, "David Lee", EmployeeType.FULL_TIME, 1000.00, True, False), 0),
        (Employee(105, "Emma Davis", EmployeeType.PART_TIME, 35.00, True, True), 80),
        (Employee(106, "Frank Wilson", EmployeeType.PART_TIME, 30.00, False, False), 120),
        (Employee(107, "Grace Brown", EmployeeType.PART_TIME, 25.00, False, True), 150),
        (Employee(108, "Henry Taylor", EmployeeType.PART_TIME, 40.00, False, False), 0),
        (Employee(109, "Ivy Chen", EmployeeType.PART_TIME, 20.00, True, False), 20),
        (Employee(110, "Jack Smith", EmployeeType.CONTRACTOR, 250.00, False, True), 20),
        (Employee(111, "Karen Thompson", EmployeeType.CONTRACTOR, 180.00, True, False), 15),
        (Employee(112, "Leo Martinez", EmployeeType.CONTRACTOR, 300.00, True, True), 18),
        (Employee(113, "Maria Garcia", EmployeeType.CONTRACTOR, 200.00, False, False), 12),
        (Employee(114, "Nathan Rodriguez", EmployeeType.CONTRACTOR, 220.00, False, False), 0),
        (Employee(115, "Olivia Anderson", EmployeeType.CONTRACTOR, 250.00, False, True), 20),
    ]


def print_statistics(payslips):
    """Print summary statistics."""
    if not payslips:
        return
    
    print("\n" + "="*70)
    print("STATISTICS BY EMPLOYEE TYPE")
    print("="*70)
    
    for emp_type in [EmployeeType.FULL_TIME, EmployeeType.PART_TIME, EmployeeType.CONTRACTOR]:
        type_payslips = [ps for ps in payslips if ps.employee.employee_type == emp_type]
        if type_payslips:
            avg_gross = sum(ps.gross_pay for ps in type_payslips) / len(type_payslips)
            avg_net = sum(ps.net_pay for ps in type_payslips) / len(type_payslips)
            print(f"\n{emp_type.value} ({len(type_payslips)} employees):")
            print(f"  Average Gross: ${avg_gross:,.2f}")
            print(f"  Average Net:   ${avg_net:,.2f}")


def main():
    """Main entry point."""
    print("\n" + "="*70)
    print("     EMPLOYEE PAYROLL CALCULATOR")
    print("="*70)
    
    if len(sys.argv) > 1:
        if sys.argv[1] == '--single':
            example_single_employee()
            return
        elif sys.argv[1] == '--custom':
            example_custom_employee()
            return
        elif sys.argv[1] == '--help':
            print("\nCommands:")
            print("  python main.py           # Complete demo (15 employees)")
            print("  python main.py --single  # Single employee example")
            print("  python main.py --custom  # Custom employee (edit main.py)")
            print("  python main.py --help    # Show this help")
            return
    
    print("\n>> Running complete demo with 15 employees")
    print("   FULL_TIME: 4 employees")
    print("   PART_TIME: 5 employees")
    print("   CONTRACTOR: 6 employees")
    
    try:
        processor = PayrollProcessor()
        employees = create_demo_employees()
        payslips = processor.process_monthly_payroll(employees)
        print_statistics(payslips)
        
        print("\n" + "="*70)
        print("[SUCCESS] Complete!")
        print("="*70)
        print("\nOther commands:")
        print("  python main.py --single  # Single employee")
        print("  python main.py --custom  # Custom employee")
        
    except Exception as e:
        print(f"\n[ERROR] {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)


if __name__ == "__main__":
    main()
