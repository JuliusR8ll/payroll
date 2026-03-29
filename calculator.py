"""
Payroll calculation business logic.
Core calculator following the Single Responsibility Principle.
"""

from typing import Dict, List
from models import Employee, PaySlip, EmployeeType
from config import PayrollConfig
from exceptions import CalculationError
from validators import PayrollCalculationValidator


class GrossPayCalculator:
    """Calculates gross pay for different employee types."""
    
    @staticmethod
    def calculate(employee: Employee, hours_or_days: float) -> float:
        """Calculate gross pay based on employee type."""
        PayrollCalculationValidator.validate_employee_object(employee)
        
        if employee.employee_type in [EmployeeType.PART_TIME, EmployeeType.CONTRACTOR]:
            PayrollCalculationValidator.validate_hours_or_days(hours_or_days)
        
        if employee.employee_type == EmployeeType.FULL_TIME:
            gross_pay = employee.pay_rate
        
        elif employee.employee_type == EmployeeType.PART_TIME:
            effective_hours = min(hours_or_days, PayrollConfig.MAX_PART_TIME_HOURS)
            
            if hours_or_days > PayrollConfig.MAX_PART_TIME_HOURS:
                print(f"[WARNING] Hours capped at {PayrollConfig.MAX_PART_TIME_HOURS} "
                      f"for {employee.name} (requested: {hours_or_days})")
            
            gross_pay = employee.pay_rate * effective_hours
        
        elif employee.employee_type == EmployeeType.CONTRACTOR:
            gross_pay = employee.pay_rate * hours_or_days
        
        else:
            raise CalculationError(f"Unknown employee type: {employee.employee_type}")
        
        if gross_pay < 0:
            raise CalculationError(f"Calculated gross pay is negative: ${gross_pay:.2f}")
        
        return round(gross_pay, PayrollConfig.DECIMAL_PLACES)


class TaxCalculator:
    """Calculates progressive tax based on tax brackets."""
    
    @staticmethod
    def calculate(gross_pay: float) -> float:
        """Calculate progressive tax based on tax brackets."""
        PayrollCalculationValidator.validate_gross_pay(gross_pay)
        
        if gross_pay == 0:
            return 0.00
        
        remaining_amount = gross_pay
        total_tax = 0.0
        previous_limit = 0
        
        for upper_limit, rate in PayrollConfig.TAX_BRACKETS:
            if remaining_amount <= 0:
                break
            
            bracket_size = upper_limit - previous_limit
            taxable_in_bracket = min(remaining_amount, bracket_size)
            tax_in_bracket = taxable_in_bracket * rate
            total_tax += tax_in_bracket
            
            remaining_amount -= taxable_in_bracket
            previous_limit = upper_limit
        
        return round(total_tax, PayrollConfig.DECIMAL_PLACES)


class DeductionsCalculator:
    """Calculates all applicable deductions for an employee."""
    
    @staticmethod
    def calculate(employee: Employee, gross_pay: float) -> Dict[str, float]:
        """Calculate all applicable deductions."""
        PayrollCalculationValidator.validate_employee_object(employee)
        PayrollCalculationValidator.validate_gross_pay(gross_pay)
        
        deductions = {}
        
        if employee.employee_type == EmployeeType.FULL_TIME:
            deductions["Health Insurance"] = round(
                PayrollConfig.HEALTH_INSURANCE_AMOUNT, 
                PayrollConfig.DECIMAL_PLACES
            )
        
        if employee.has_retirement:
            retirement_amount = gross_pay * PayrollConfig.RETIREMENT_RATE
            deductions["Retirement Contribution"] = round(
                retirement_amount, 
                PayrollConfig.DECIMAL_PLACES
            )
        
        if employee.is_union_member:
            deductions["Union Dues"] = round(
                PayrollConfig.UNION_DUES, 
                PayrollConfig.DECIMAL_PLACES
            )
        
        total_deductions = sum(deductions.values())
        if total_deductions > gross_pay:
            print(f"[WARNING] Total deductions (${total_deductions:.2f}) exceed gross pay "
                  f"(${gross_pay:.2f}) for {employee.name}")
        
        return deductions


class PayrollProcessor:
    """Main payroll processor that orchestrates all calculations."""
    
    def __init__(self):
        self.gross_pay_calculator = GrossPayCalculator()
        self.tax_calculator = TaxCalculator()
        self.deductions_calculator = DeductionsCalculator()
    
    def calculate_gross_pay(self, employee: Employee, hours_or_days: float) -> float:
        """Calculate gross pay."""
        return self.gross_pay_calculator.calculate(employee, hours_or_days)
    
    def calculate_tax(self, gross_pay: float) -> float:
        """Calculate tax."""
        return self.tax_calculator.calculate(gross_pay)
    
    def calculate_deductions(self, employee: Employee, gross_pay: float) -> Dict[str, float]:
        """Calculate deductions."""
        return self.deductions_calculator.calculate(employee, gross_pay)
    
    def generate_payslip(self, employee: Employee, hours_or_days: float) -> PaySlip:
        """Generate a complete payslip for an employee."""
        try:
            gross_pay = self.gross_pay_calculator.calculate(employee, hours_or_days)
            tax_amount = self.tax_calculator.calculate(gross_pay)
            deductions = self.deductions_calculator.calculate(employee, gross_pay)
            total_deductions = sum(deductions.values())
            net_pay = round(
                gross_pay - tax_amount - total_deductions, 
                PayrollConfig.DECIMAL_PLACES
            )
            
            if net_pay < 0:
                print(f"[WARNING] Negative net pay (${net_pay:.2f}) for {employee.name}. "
                      f"Deductions exceed gross pay after tax.")
                net_pay = 0.00
            
            return PaySlip(
                employee=employee,
                gross_pay=gross_pay,
                tax_amount=tax_amount,
                deductions=deductions,
                net_pay=net_pay
            )
        
        except Exception as e:
            raise CalculationError(
                f"Failed to generate payslip for {employee.name}: {str(e)}"
            )
    
    def process_monthly_payroll(self, employee_list: List[tuple]) -> List[PaySlip]:
        """
        Process payroll for multiple employees.
        
        Args:
            employee_list: List of tuples (Employee, hours_or_days)
        
        Returns:
            List of PaySlip objects
        """
        PayrollCalculationValidator.validate_employee_list(employee_list)
        
        if len(employee_list) == 0:
            print("[WARNING] No employees to process")
            return []
        
        payslips = []
        failed_employees = []
        
        print("\n" + "=" * 70)
        print("MONTHLY PAYROLL PROCESSING")
        print("=" * 70)
        
        for idx, item in enumerate(employee_list):
            if not isinstance(item, tuple) or len(item) != 2:
                print(f"[ERROR] Invalid item at index {idx}. "
                      f"Expected (Employee, hours_or_days) tuple")
                failed_employees.append(f"Index {idx}: Invalid tuple format")
                continue
            
            employee, hours_or_days = item
            
            try:
                payslip = self.generate_payslip(employee, hours_or_days)
                payslips.append(payslip)
                print(payslip)
            except Exception as e:
                error_msg = f"{employee.name if hasattr(employee, 'name') else 'Unknown'}: {str(e)}"
                failed_employees.append(error_msg)
                print(f"[ERROR] processing employee: {error_msg}\n")
        
        # Print summary
        if payslips:
            self._print_summary(payslips, failed_employees)
        
        return payslips
    
    def _print_summary(self, payslips: List[PaySlip], failed_employees: List[str]) -> None:
        """Print payroll summary statistics."""
        total_gross = sum(ps.gross_pay for ps in payslips)
        total_tax = sum(ps.tax_amount for ps in payslips)
        total_deductions = sum(sum(ps.deductions.values()) for ps in payslips)
        total_net = sum(ps.net_pay for ps in payslips)
        
        print("=" * 70)
        print("PAYROLL SUMMARY")
        print("=" * 70)
        print(f"Total Employees Processed: {len(payslips)}")
        if failed_employees:
            print(f"Failed Employees:          {len(failed_employees)}")
        print(f"Total Gross Pay:           ${total_gross:,.2f}")
        print(f"Total Tax:                 ${total_tax:,.2f}")
        print(f"Total Deductions:          ${total_deductions:,.2f}")
        print(f"Total Net Pay:             ${total_net:,.2f}")
        print("=" * 70)
        
        if failed_employees:
            print("\n[WARNING] FAILED EMPLOYEES:")
            for error in failed_employees:
                print(f"  - {error}")
            print("=" * 70)
