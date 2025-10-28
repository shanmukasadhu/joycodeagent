"""
Test to reproduce reported bug: float16 inputs to astropy.units.Quantity are upcast to float64.
This test MUST fail on the original code (where float16 is incorrectly upcast) and should pass after the fix.
"""
import numpy as np
from astropy import units as u


def test_float16_scalar_and_array_preserve_dtype():
    """Quantity creation from float16 scalar and array should preserve float16 dtype (bug reproduction)."""
    print("Creating Quantity from np.float16 scalar and array; expecting dtype float16, not float64")

    q_scalar = np.float16(1) * u.km
    q_array = np.array([1, 2, 3], dtype=np.float16) * u.m

    print("Scalar dtype:", q_scalar.dtype)
    print("Array dtype:", q_array.dtype)

    # These assertions are expected to fail on the buggy/original code where dtype becomes float64
    assert q_scalar.dtype == np.float16, (
        f"Expected dtype float16 for scalar Quantity, got {q_scalar.dtype}")
    assert q_array.dtype == np.float16, (
        f"Expected dtype float16 for array Quantity, got {q_array.dtype}")

    print("PASS: float16 dtype preserved for both scalar and array quantities")
