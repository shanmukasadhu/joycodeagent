"""
Edge case tests near the trailing newline bug for Django's username validators.
These should PASS on both the original and the fixed code.
"""

import pytest
from django.contrib.auth.validators import ASCIIUsernameValidator, UnicodeUsernameValidator
from django.core.exceptions import ValidationError


def test_internal_newline_is_rejected():
    """A newline inside the username (not trailing) must be rejected by both validators."""
    print("Running edge case: internal newline should be rejected...")
    for V in (ASCIIUsernameValidator, UnicodeUsernameValidator):
        v = V()
        with pytest.raises(ValidationError):
            v("user\nname")
    print("PASS: Internal newline rejected by both validators")


def test_trailing_carriage_return_is_rejected():
    """A trailing carriage return (\r) isn't a newline and must be rejected in both versions."""
    print("Running edge case: trailing carriage return should be rejected...")
    for V in (ASCIIUsernameValidator, UnicodeUsernameValidator):
        v = V()
        with pytest.raises(ValidationError):
            v("user\r")
    print("PASS: Trailing carriage return rejected by both validators")
