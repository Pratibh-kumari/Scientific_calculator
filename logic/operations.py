import math
import re


class CalculatorOperations:
    def __init__(self):
        self.constants = {
            'π': math.pi,
            'e': math.e
        }

    def evaluate_expression(self, expression):
        """Safely evaluate mathematical expression"""
        try:
            # Replace constants
            for const, value in self.constants.items():
                expression = expression.replace(const, str(value))

            # Replace scientific functions with math module calls
            expression = self._replace_functions(expression)

            # Use a safe evaluation method
            return self._safe_eval(expression)
        except Exception as e:
            raise ValueError(f"Invalid expression: {str(e)}")

    def _replace_functions(self, expr):
        """Replace function names with math module equivalents"""
        replacements = {
            'sin(': 'sin(',
            'cos(': 'cos(',
            'tan(': 'tan(',
            'log(': 'log10(',  # log is base 10
            'ln(': 'log(',      # ln is natural log
            'sqrt(': 'sqrt(',
            'pow(': 'pow(',
        }

        for func, math_func in replacements.items():
            expr = expr.replace(func, math_func)

        return expr

    def _safe_eval(self, expr):
        """Safe evaluation using allowed names only"""
        # Define allowed names
        allowed_names = {
            k: v for k, v in math.__dict__.items() if not k.startswith("__")
        }
        # Add trigonometric functions that work in degrees
        allowed_names.update({
            "sin": lambda x: math.sin(math.radians(x)),
            "cos": lambda x: math.cos(math.radians(x)),
            "tan": lambda x: math.tan(math.radians(x)),
            "__builtins__": {}
        })

        try:
            result = eval(expr, allowed_names)
            # Check for division by zero or other math errors
            if isinstance(result, complex) or math.isnan(result) or math.isinf(result):
                raise ValueError("Invalid mathematical result")
            return result
        except ZeroDivisionError:
            raise ValueError("Division by zero")
        except Exception as e:
            raise ValueError(f"Evaluation error: {str(e)}")

    def calculate_sin(self, x):
        return math.sin(math.radians(x))  # Assuming degrees

    def calculate_cos(self, x):
        return math.cos(math.radians(x))

    def calculate_tan(self, x):
        return math.tan(math.radians(x))

    def calculate_log(self, x):
        if x <= 0:
            raise ValueError("Logarithm undefined for non-positive numbers")
        return math.log10(x)

    def calculate_ln(self, x):
        if x <= 0:
            raise ValueError("Natural log undefined for non-positive numbers")
        return math.log(x)

    def calculate_sqrt(self, x):
        if x < 0:
            raise ValueError("Square root undefined for negative numbers")
        return math.sqrt(x)

    def calculate_power(self, base, exp):
        return math.pow(base, exp)

    def calculate_square(self, x):
        return x ** 2