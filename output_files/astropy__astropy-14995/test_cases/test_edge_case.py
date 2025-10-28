"""
Edge-case tests for NDDataRef mask propagation that avoid the buggy path but are close to it.
These should PASS on both buggy and fixed code.
"""
import numpy as np
import sys, os
sys.path.insert(0, os.getcwd())
from astropy.nddata import NDDataRef


def _safe_or(a, b):
    """Handle None masks gracefully to emulate expected behavior."""
    if a is None and b is None:
        return None
    if a is None:
        return np.array(b, copy=True)
    if b is None:
        return np.array(a, copy=True)
    return np.bitwise_or(a, b)


def test_custom_handle_mask_gracefully_handles_none_masks():
    """Using a custom handle_mask that tolerates None avoids the error path."""
    print("[test] custom handle_mask handles None for masked * scalar and masked * no-mask")
    arr = np.array([[5, 6], [7, 8]])
    mask = np.array([[0, 1], [2, 0]], dtype=int)
    masked = NDDataRef(arr, mask=mask)
    nomask = NDDataRef(arr)

    r1 = masked.multiply(1.0, handle_mask=_safe_or)
    r2 = masked.multiply(nomask, handle_mask=_safe_or)

    assert r1.mask is not None and r2.mask is not None
    np.testing.assert_array_equal(r1.mask, mask)
    np.testing.assert_array_equal(r2.mask, mask)
    assert r1.mask is not mask and r2.mask is not mask, "Result masks should be copies"
    print("[ok] custom handle_mask provided expected propagation without errors")
