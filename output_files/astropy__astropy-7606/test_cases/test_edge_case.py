"""Edge cases near the reported bug that should always work on both versions.

These tests avoid comparing an UnrecognizedUnit directly to None on either
side (which is the exact bug), but exercise nearby behavior.
"""
from astropy import units as u


def test_unrecognized_vs_number_is_false():
    print('Testing <UnrecognizedUnit> == number returns False...')
    x = u.Unit('asdf', parse_strict='silent')
    assert (x == 1) is False
    assert (x == 1.0) is False
    print('PASS: x == number is False')


def test_unrecognized_vs_recognized_is_false():
    print('Testing <UnrecognizedUnit> == recognized unit returns False...')
    x = u.Unit('asdf', parse_strict='silent')
    assert (x == u.m) is False
    print('PASS: x == u.m is False')
