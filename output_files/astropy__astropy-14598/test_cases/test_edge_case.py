"""
Edge-case tests around long string handling that should pass on both versions.
These avoid the specific problematic pattern of ending with doubled quotes.
"""

import os
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)

from astropy.io import fits


def test_long_string_without_quotes_roundtrip():
    """A long string that triggers CONTINUE but has no quotes should round-trip."""
    print("Edge case: long string without quotes round-trip")
    v = "x" * 200  # long enough to require CONTINUE
    c1 = fits.Card('LONG', v)
    s = str(c1)
    c2 = fits.Card.fromstring(s)
    assert c2.value == v, "Long string without quotes should round-trip unchanged"
    print("PASS: long string without quotes preserved")


def test_long_string_with_single_apostrophe_not_at_end():
    """Long string containing a single apostrophe (escaped in FITS) not at the end."""
    print("Edge case: long string with apostrophe not at end round-trip")
    v = ("y" * 60) + "'" + ("y" * 40)  # apostrophe inside, not at boundary/end
    c1 = fits.Card('LONG2', v)
    s = str(c1)
    c2 = fits.Card.fromstring(s)
    assert c2.value == v, "Value changed after round-trip: {} vs {} image={}".format(repr(c2.value), repr(v), repr(s))
    print("PASS: long string with internal apostrophe preserved")
