"""
Tests that reproduce the reported bug in astropy.io.fits.Card where doubled single
quotes inside long string values (especially at the end) can be reduced to a
single quote after a round-trip through string formatting + fromstring parsing.

This test should FAIL on the original buggy implementation and PASS after the fix.
"""

import os
import sys

# Ensure local package import from repository root
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)

from astropy.io import fits


def test_roundtrip_trailing_double_quote_regression():
    """Round-trip a value ending with two single quotes across a range of lengths.

    The original bug manifests for some lengths due to CONTINUE card handling.
    This asserts that round-trip preserves the exact value for all n in [60, 70).
    """
    print("Starting regression test: trailing double-quote round-trip consistency")
    failures = []
    for n in range(60, 70):
        v = ("x" * n) + "''"
        card1 = fits.Card('CONFIG', v)
        image = str(card1)
        card2 = fits.Card.fromstring(image)
        if card2.value != card1.value:
            failures.append((n, card1.value, card2.value, image))
    if failures:
        for n, v1, v2, img in failures:
            print("Mismatch at n={}:\n  orig={}\n  new ={}\n  image={}".format(n, repr(v1), repr(v2), repr(img)))
    assert not failures, "Bug reproduction: value changed after round-trip for some lengths (see prints)"
    print("PASS: trailing double-quote regression scenario preserved for all lengths")


essential_lengths = list(range(50, 70))

def test_roundtrip_embedded_double_quote_with_suffix_regression():
    """Round-trip a value containing two single quotes followed by suffix.

    This mirrors the reporter's second example and should preserve equality for
    all n in [50, 70). The buggy implementation often reduces the pair to a
    single quote for some lengths.
    """
    print("Starting regression test: embedded double-quote + suffix round-trip consistency")
    failures = []
    for n in essential_lengths:
        v = ("x" * n) + "''" + ("x" * 10)
        card1 = fits.Card('CONFIG', v)
        image = str(card1)
        card2 = fits.Card.fromstring(image)
        if card2.value != card1.value:
            failures.append((n, len(card1.value), card1.value, card2.value))
    if failures:
        for n, L, v1, v2 in failures:
            print("Mismatch at n={}, len={}:\n  orig={}\n  new ={}".format(n, L, repr(v1), repr(v2)))
    assert not failures, "Bug reproduction: embedded double-quote value changed after round-trip (see prints)"
    print("PASS: embedded double-quote + suffix scenario preserved for all lengths")
