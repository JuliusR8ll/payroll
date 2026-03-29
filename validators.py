"""
Validation logic for the payroll system.
Separates validation concerns following the Single Responsibility Principle.
"""

from typing import TYPE_CHECKING
from config import PayrollConfig
from exceptions import ValidationError

if TYPE_CHECKING:
    from models import Employee, EmployeeType


class EmployeeValidator:
    """Validates employee data."""
    
    @staticmethod
    def validate(employee: 'Employee') -> None:
        """Validate all employee fields."""
        EmployeeValidator._validate_id(employee.id)
        EmployeeValidator._validate_name(employee.name)
        EmployeeValidator._validate_employee_type(employee.employee_type)
        EmployeeValidator._validate_pay_rate(employee.pay_rate)
        EmployeeValidator._validate_boolean_flags(employee)
    
    @staticmethod
    def _validate_id(employee_id: int) -> None:
        """Validate employee ID."""
        if not isinstance(employee_id, int):
            raise ValidationError(
                f"Employee ID must be an integer, got {type(employee_id).__name__}"
            )
        if employee_id <= 0:
            raise ValidationError(f"Employee ID must be positive, got {employee_id}")
    
    @staticmethod
    def _validate_name(name: str) -> None:
        """Validate employee name."""
        if not isinstance(name, str):
            raise ValidationError(
                f"Employee name must be a string, got {type(name).__name__}"
            )
        if not name or not name.strip():
            raise ValidationError("Employee name cannot be empty")
    
    @staticmethod
    def _validate_employee_type(employee_type) -> None:
        """Validate employee type."""
        from models import EmployeeType
        if not isinstance(employee_type, EmployeeType):
            raise ValidationError(f"Invalid employee type: {employee_type}")
    
    @staticmethod
    def _validate_pay_rate(pay_rate: float) -> None:
        """Validate pay rate."""
        if not isinstance(pay_rate, (int, float)):
            raise ValidationError(
                f"Pay rate must be a number, got {type(pay_rate).__name__}"
            )
        if pay_rate < 0:
            raise ValidationError(f"Pay rate cannot be negative, got {pay_rate}")
        if pay_rate > PayrollConfig.MAX_PAY_RATE:
            raise ValidationError(
                f"Pay rate seems unreasonably high: ${pay_rate:,.2f}"
            )
    
    @staticmethod
    def _validate_boolean_flags(employee: 'Employee') -> None:
        """Validate boolean flags."""
        if not isinstance(employee.is_union_member, bool):
            raise ValidationError(
                f"is_union_member must be boolean, got {type(employee.is_union_member).__name__}"
            )
        if not isinstance(employee.has_retirement, bool):
            raise ValidationError(
                f"has_retirement must be boolean, got {type(employee.has_retirement).__name__}"
            )


class PayrollCalculationValidator:
    """Validates payroll calculation inputs."""
    
    @staticmethod
    def validate_employee_object(employee) -> None:
        """Validate that the employee is a valid Employee object."""
        from models import Employee
        if not isinstance(employee, Employee):
            raise ValidationError(
                f"Invalid employee object: expected Employee, got {type(employee).__name__}"
            )
    
    @staticmethod
    def validate_hours_or_days(hours_or_days: float, context: str = "") -> None:
        """Validate hours or days worked."""
        if not isinstance(hours_or_days, (int, float)):
            raise ValidationError(
                f"hours_or_days must be a number, got {type(hours_or_days).__name__}"
            )
        
        if hours_or_days < PayrollConfig.MIN_HOURS_OR_DAYS:
            raise ValidationError(f"hours_or_days cannot be negative: {hours_or_days}")
        
        if hours_or_days > PayrollConfig.MAX_HOURS_OR_DAYS:
            raise ValidationError(
                f"hours_or_days ({hours_or_days}) exceeds maximum reasonable limit "
                f"({PayrollConfig.MAX_HOURS_OR_DAYS})"
            )
    
    @staticmethod
    def validate_gross_pay(gross_pay: float) -> None:
        """Validate gross pay amount."""
        if not isinstance(gross_pay, (int, float)):
            raise ValidationError(
                f"gross_pay must be a number, got {type(gross_pay).__name__}"
            )
        
        if gross_pay < 0:
            raise ValidationError(f"gross_pay cannot be negative: {gross_pay}")
    
    @staticmethod
    def validate_employee_list(employee_list) -> None:
        """Validate that employee_list is a proper list."""
        if not isinstance(employee_list, list):
            raise ValidationError(
                f"employee_list must be a list, got {type(employee_list).__name__}"
            )
