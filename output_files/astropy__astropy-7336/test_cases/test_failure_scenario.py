"""
Test to reproduce the reported bug: astropy.units.quantity_input decorator fails
when applied to a constructor (__init__) that has a return type annotation of None.

Expected behavior after fix: Instantiating the class should not raise an exception.
On the buggy/original code, an AttributeError is raised because the decorator tries
to call .to(None) on the None return value from __init__.
"""
import os
import sys

# Ensure local repository is importable
sys.path.insert(0, '/testbed')

import astropy.units as u


class PoC(object):
    @u.quantity_input
    def __init__(self, voltage: u.V) -> None:
        # Constructor returns None by definition; store a simple attribute
        self.voltage = voltage


def test_constructor_with_return_none_annotation():
    print("Creating PoC instance with 1 * u.V ...")
    poc = PoC(1.0 * u.V)
    # If the bug is present, the line above raises AttributeError: 'NoneType' object has no attribute 'to'
    # After the fix, we reach the assertions below.
    assert isinstance(poc, PoC), "Instantiation should return a PoC instance"
    assert poc.voltage.unit.is_equivalent(u.V), "Stored voltage should be a quantity with voltage unit"
    print("PASS: Instantiation completed without error and attributes are set")
