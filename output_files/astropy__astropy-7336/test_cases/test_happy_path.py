"""
Happy path test: Basic functionality of quantity_input on a regular function
with a valid return unit annotation should work and convert the return value.
This should pass on both original and fixed code.
"""
import os
import sys

# Ensure local repository is importable
sys.path.insert(0, '/testbed')

import astropy.units as u


@u.quantity_input
def to_degrees(angle: u.arcsec) -> u.deg:
    # Return a quantity in arcsec; decorator should convert to degrees via return annotation
    return 1.0 * u.arcsec if angle.unit.is_equivalent(u.arcsec) else angle


def test_function_return_conversion():
    print("Calling to_degrees with 1 * u.arcsec ...")
    out = to_degrees(1.0 * u.arcsec)
    print("Result:", out)
    assert isinstance(out, u.Quantity), "Output must be a Quantity"
    assert out.unit is u.deg, "Decorator should convert return value to degrees"
    # 1 arcsec in deg
    assert out.value == (1.0 * u.arcsec).to(u.deg).value, "Numeric value should match arcsec->deg conversion"
    print("PASS: Happy path conversion works as expected")
