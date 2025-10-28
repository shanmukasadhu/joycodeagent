"""
Happy-path tests for astropy.io.fits.Card string handling that should always pass.
These validate standard quoting and round-trip for typical scenarios.
"""

import os
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)

from astropy.io import fits


def test_basic_string_roundtrip_no_continue():
    """Short strings without CONTINUE should round-trip unchanged."""
    print("Happy path: basic short string round-trips")
    values = [
        "",
        "just text",
        "has ' apostrophe",
        "double '' quotes inside",
    ]
    for v in values:
        c1 = fits.Card('KEY', v, comment='ok')
        s = str(c1)
        c2 = fits.Card.fromstring(s)
        assert c2.value == v, "Round-trip failed for value={} image={}".format(repr(v), repr(s))
        assert c2.comment == 'ok', "Comment should be preserved on round-trip"
    print("PASS: basic short string round-trips and comments preserved")


def test_non_string_values_basic():
    """Non-string values are unaffected by the string quoting logic."""
    print("Happy path: non-string values")
    cases = [
        ('INT', 42),
        ('FLT', 3.14159),
        ('BOOL', True),
    ]
    for k, v in cases:
        c1 = fits.Card(k, v)
        s = str(c1)
        c2 = fits.Card.fromstring(s)
        assert c2.value == v, "Round-trip failed for {}={} image={}".format(k, repr(v), repr(s))
    print("PASS: non-string values round-trip correctly")
