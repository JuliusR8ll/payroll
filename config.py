"""
Configuration constants for the payroll system.
Centralizes all configuration values following the Single Responsibility Principle.
"""


class PayrollConfig:
    """Configuration constants for payroll calculations."""
    
    # Tax brackets: (upper_limit, rate)
    TAX_BRACKETS = [
        (1000, 0.00),    # 0% for first $1000
        (3000, 0.10),    # 10% for $1001-$3000
        (5000, 0.20),    # 20% for $3001-$5000
        (float('inf'), 0.30)  # 30% above $5000
    ]
    
    # Deduction amounts
    HEALTH_INSURANCE_AMOUNT = 150.00
    RETIREMENT_RATE = 0.05
    UNION_DUES = 50.00
    
    # Work hour/day limits
    MAX_PART_TIME_HOURS = 120
    MIN_HOURS_OR_DAYS = 0
    MAX_HOURS_OR_DAYS = 744  # Maximum hours in a month (31 days * 24 hours)
    
    # Validation limits
    MAX_PAY_RATE = 1000000.00
    DECIMAL_PLACES = 2
