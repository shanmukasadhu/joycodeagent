"""
Edge case tests near the reported issue that should pass on both original and fixed code.
We verify that explicitly setting dtype to float16 when constructing a Quantity works,
and that values are correctly represented within float16 precision.
"""
import numpy as np
from astropy.units import Quantity
from astropy import units as u


def test_explicit_float16_dtype_in_constructor():
    """Explicit dtype=np.float16 should be honored for both scalar and array inputs."""
    print("Testing explicit dtype=np.float16 in Quantity constructor for scalar and array")

    q_scalar = Quantity(np.float16(3.25), u.km, dtype=np.float16)
    q_array = Quantity(np.array([1.5, 2.5, 3.5], dtype=np.float16), u.m, dtype=np.float16)

    print("Scalar explicit float16 dtype:", q_scalar.dtype)
    print("Array explicit float16 dtype:", q_array.dtype)

    assert q_scalar.dtype == np.float16, f"Expected float16, got {q_scalar.dtype}"
    assert q_array.dtype == np.float16, f"Expected float16, got {q_array.dtype}"

    # Basic numerical sanity within float16 precision
    assert np.isclose(q_scalar.value, np.float16(3.25)).item(), "Scalar value mismatch"
    assert np.allclose(q_array.value, np.array([1.5, 2.5, 3.5], dtype=np.float16)), "Array values mismatch"

    print("PASS: Edge case with explicit dtype float16 behaves correctly")
