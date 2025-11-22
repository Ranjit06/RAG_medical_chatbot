"""
Custom Exception Module
-----------------------

This module defines a CustomException class to provide enriched error reporting.
It captures the original error message along with the file name and line number where the exception occurred.

Features:
- Wraps underlying exceptions with additional context (file and line number).
- Helps trace and debug errors efficiently.
- Provides consistent error formatting across the application.

Usage:
    try:
        # some code that may raise an error
    except Exception as e:
        raise CustomException("Something went wrong", e)

Future Scope:
-------------
- Integrate with logging to automatically log exceptions.
- Add support for traceback formatting or full stack trace printing.
- Allow structured output (e.g., as dict or JSON) for API/logging integration.
- Extend to handle custom error codes or types for business logic errors.
- Add support for nested exceptions (chaining multiple error contexts).

This utility improves traceability and standardizes error handling for better debugging and production monitoring.
"""

import sys

class CustomException(Exception):
    def __init__(self, message: str, error_detail: Exception = None):
        self.error_message = self.get_detailed_error_message(message, error_detail)
        super().__init__(self.error_message)

    @staticmethod
    def get_detailed_error_message(message, error_detail):
        _, _, exc_tb = sys.exc_info()
        file_name = exc_tb.tb_frame.f_code.co_filename if exc_tb else "Unknown File"
        line_number = exc_tb.tb_lineno if exc_tb else "Unknown Line"
        return f"{message} | Error: {error_detail} | File: {file_name} | Line: {line_number}"

    def __str__(self):
        return self.error_message