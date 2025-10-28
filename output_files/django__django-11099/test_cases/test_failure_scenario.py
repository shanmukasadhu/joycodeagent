"""
Failure scenario test for Django's username validators allowing a trailing newline.
This test MUST fail on the original code (which incorrectly accepts 'user\n')
and MUST pass after the fix (using \A...\Z anchors) is applied.
"""

import pytest
from django.contrib.auth.validators import ASCIIUsernameValidator, UnicodeUsernameValidator
from django.core.exceptions import ValidationError


def test_trailing_newline_is_rejected_ascii():
    """ASCIIUsernameValidator should reject a username ending with a newline."""
    print("Running failure scenario: ASCII validator should reject trailing newline...")
    v = ASCIIUsernameValidator()
    # Expected to fail on buggy code because it doesn't raise ValidationError.
    with pytest.raises(ValidationError):
        v("user\n")
    print("PASS: ASCII validator rejected trailing newline (post-fix)")


def test_trailing_newline_is_rejected_unicode():
    """UnicodeUsernameValidator should reject a username ending with a newline."""
    print("Running failure scenario: Unicode validator should reject trailing newline...")
    v = UnicodeUsernameValidator()
    # Expected to fail on buggy code because it doesn't raise ValidationError.
    with pytest.raises(ValidationError):
        v("user\n")
    print("PASS: Unicode validator rejected trailing newline (post-fix)")
