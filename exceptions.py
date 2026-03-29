"""
Custom exceptions for the payroll system.
Follows Single Responsibility Principle by separating error handling.
"""


class PayrollException(Exception):
    """
    Base exception for payroll-related errors.
    Provides clear error messages for validation and calculation failures.
    """
    pass


class ValidationError(PayrollException):
    """Validation errors in employee data."""
    pass


class CalculationError(PayrollException):
    """Errors during payroll calculations."""
    pass
