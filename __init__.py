"""
Employee Payroll Calculator Package

A modular payroll calculation system following SOLID principles.

Modules:
    - models: Data models (Employee, PaySlip, EmployeeType)
    - config: Configuration constants
    - exceptions: Custom exceptions
    - validators: Input validation logic
    - calculator: Business logic for payroll calculations
    - main: Main entry point and demonstration

Usage:
    python main.py
"""

from models import Employee, PaySlip, EmployeeType
from calculator import PayrollProcessor
from exceptions import PayrollException, ValidationError, CalculationError
from config import PayrollConfig

__version__ = "2.0.0"
__author__ = "Payroll System Team"

__all__ = [
    'Employee',
    'PaySlip',
    'EmployeeType',
    'PayrollProcessor',
    'PayrollException',
    'ValidationError',
    'CalculationError',
    'PayrollConfig',
]
