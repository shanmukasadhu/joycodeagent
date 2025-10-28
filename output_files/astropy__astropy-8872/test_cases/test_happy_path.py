"""
Happy path tests for astropy.units.Quantity dtype behavior that should pass
on both the original and the fixed code. These confirm typical functionality
works: float32 and float64 inputs preserve dtype when combined with units.
"""
import numpy as np
from astropy import units as u


def test_float32_and_float64_preserve_dtype_scalar_and_array():
    """float32/float64 dtypes should be preserved for scalar and array quantities."""
    print("Testing float32 and float64 dtype preservation for scalar and array quantities")

    # Scalars
    q32_s = np.float32(1.5) * u.km
    q64_s = np.float64(2.5) * u.km

    print("Scalar float32 dtype:", q32_s.dtype)
    print("Scalar float64 dtype:", q64_s.dtype)

    assert q32_s.dtype == np.float32, f"Expected float32, got {q32_s.dtype}"
    assert q64_s.dtype == np.float64, f"Expected float64, got {q64_s.dtype}"

    # Arrays
    q32_a = np.array([1, 2, 3], dtype=np.float32) * u.m
    q64_a = np.array([1, 2, 3], dtype=np.float64) * u.m

    print("Array float32 dtype:", q32_a.dtype)
    print("Array float64 dtype:", q64_a.dtype)

    assert q32_a.dtype == np.float32, f"Expected float32, got {q32_a.dtype}"
    assert q64_a.dtype == np.float64, f"Expected float64, got {q64_a.dtype}"

    print("PASS: Happy path dtype preservation confirmed for float32 and float64")
