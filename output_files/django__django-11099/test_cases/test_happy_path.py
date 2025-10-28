"""
Happy path tests for Django's username validators.
These tests should PASS on both the original and the fixed code.
They confirm normal, valid usernames are accepted.
"""

from django.contrib.auth.validators import ASCIIUsernameValidator, UnicodeUsernameValidator


def test_valid_ascii_usernames():
    """ASCIIUsernameValidator should accept common valid usernames."""
    print("Running happy path: ASCII valid usernames accepted...")
    v = ASCIIUsernameValidator()
    valid = [
        "glenn",
        "JEAN-MARC",
        "user.name",
        "user-name",
        "user_name",
        "user+tag",
        "user@host",
    ]
    for name in valid:
        v(name)
    print("PASS: ASCII valid usernames accepted")


def test_valid_unicode_usernames():
    """UnicodeUsernameValidator should accept unicode usernames."""
    print("Running happy path: Unicode valid usernames accepted...")
    v = UnicodeUsernameValidator()
    valid = [
        "joe",
        "René",
        "أحمد",
        "ᴮᴵᴳᴮᴵᴿᴰ",
        "ユーザー",
    ]
    for name in valid:
        v(name)
    print("PASS: Unicode valid usernames accepted")
