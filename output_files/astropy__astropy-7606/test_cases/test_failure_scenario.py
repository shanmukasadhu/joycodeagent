"""Test that reproduces the reported bug: comparing UnrecognizedUnit to None.
This MUST fail on the original code (raises TypeError), and pass once fixed
(the comparison should evaluate to False).
"""
from astropy import units as u

def test_unrecognized_unit_eq_none_is_false():
    x = u.Unit('asdf', parse_strict='silent')  # UnrecognizedUnit
    print('Created UnrecognizedUnit:', x)
    # On buggy code, the next line raises TypeError: "None is not a valid Unit"
    # On fixed code, it should simply return False.
    assert (x == None) is False  # noqa: E711
    print('PASS: x == None correctly returned False')
