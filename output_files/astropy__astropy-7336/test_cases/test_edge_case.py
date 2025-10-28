"""
Edge case test: Use quantity_input on __init__ WITHOUT a return annotation and
with a parameter that has default None. The decorator should allow None when the
parameter default is None, and instantiation should succeed. This is close to
the reported issue (constructor + decorator) but does not trigger the bug.
"""
import os
import sys

# Ensure local repository is importable
sys.path.insert(0, '/testbed')

import astropy.units as u


class AcceptNone:
    @u.quantity_input
    def __init__(self, length: u.m = None):
        # Accept None by default; decorator should pass it through
        self.length = length


def test_constructor_allows_none_default():
    print("Instantiating AcceptNone() with default None ...")
    obj = AcceptNone()
    assert isinstance(obj, AcceptNone)
    assert obj.length is None, "Length should remain None when default is None"
    print("PASS: AcceptNone() instantiated with default None")


def test_constructor_with_quantity_argument():
    print("Instantiating AcceptNone(5 * u.m) ...")
    obj = AcceptNone(5.0 * u.m)
    assert isinstance(obj, AcceptNone)
    assert isinstance(obj.length, u.Quantity)
    assert obj.length.unit.is_equivalent(u.m)
    assert obj.length.to_value(u.m) == 5.0
    print("PASS: AcceptNone instantiated with Quantity argument")
