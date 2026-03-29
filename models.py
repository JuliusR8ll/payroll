"""
Data models for the payroll system.
Contains Employee, PaySlip, and EmployeeType following the Single Responsibility Principle.
"""

from enum import Enum
from dataclasses import dataclass, field
from typing import Dict


class EmployeeType(Enum):
    """Enumeration for different types of employees."""
    FULL_TIME = "FULL_TIME"
    PART_TIME = "PART_TIME"
    CONTRACTOR = "CONTRACTOR"


@dataclass
class Employee:
    """Employee data model."""
    id: int
    name: str
    employee_type: EmployeeType
    pay_rate: float
    is_union_member: bool = False
    has_retirement: bool = False
    
    def __post_init__(self):
        from validators import EmployeeValidator
        EmployeeValidator.validate(self)


@dataclass
class PaySlip:
    """Payslip data model."""
    employee: Employee
    gross_pay: float
    tax_amount: float
    deductions: Dict[str, float] = field(default_factory=dict)
    net_pay: float = 0.0

    def __str__(self) -> str:
        lines = [
            "=" * 70,
            f"PAYSLIP FOR: {self.employee.name} (ID: {self.employee.id})",
            f"Employee Type: {self.employee.employee_type.value}",
            "=" * 70,
            f"Gross Pay:        ${self.gross_pay:>12.2f}",
            f"Tax Amount:       ${self.tax_amount:>12.2f}",
        ]
        
        if self.deductions:
            lines.append("-" * 70)
            lines.append("DEDUCTIONS:")
            for deduction_name, amount in self.deductions.items():
                lines.append(f"  {deduction_name:<25} ${amount:>12.2f}")
            total_deductions = sum(self.deductions.values())
            lines.append(f"  {'Total Deductions':<25} ${total_deductions:>12.2f}")
        
        lines.extend([
            "-" * 70,
            f"NET PAY:          ${self.net_pay:>12.2f}",
            "=" * 70,
            ""
        ])
        
        return "\n".join(lines)
