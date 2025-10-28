"""Tests that should pass on both original and fixed code.
Validates unaffected, normal functionality.
"""
from astropy import units as u

def test_recognized_unit_vs_none_is_false():
    print('Testing recognized unit equality against None...')
    assert (u.m == None) is False  # noqa: E711
    print('PASS: u.m == None is False as expected')


def test_unrecognized_units_equality_by_name():
    print('Testing equality between identical unrecognized unit names...')
    x1 = u.Unit('asdf', parse_strict='silent')
    x2 = u.Unit('asdf', parse_strict='silent')
    y = u.Unit('qwer', parse_strict='silent')
    assert x1 == x2
    assert x1 != y
    print('PASS: Unrecognized units compare equal only when names match')
