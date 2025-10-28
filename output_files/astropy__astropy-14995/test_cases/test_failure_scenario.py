"""
Test suite: Reproduce reported bug in NDDataRef mask propagation (Astropy v5.3 regression)

This test MUST fail on buggy code (raises TypeError), and PASS after the fix.
Bug context: When one operand has no mask and handle_mask=np.bitwise_or is used,
NDDataRef arithmetic incorrectly attempts to apply bitwise_or to (mask, None),
causing a TypeError. Expected behavior: copy over the existing mask to the result.
"""
import numpy as np
import sys, os
# Ensure local astropy is importable
sys.path.insert(0, os.getcwd())
from astropy.nddata import NDDataRef


def _make_data():
    array = np.array([[0, 1, 0], [1, 0, 1], [0, 1, 0]])
    mask = np.array([[0, 1, 64], [8, 0, 1], [2, 1, 0]])
    return array, mask


def test_mask_propagation_with_scalar_when_other_has_no_mask():
    """Reproduce: mask * scalar with handle_mask=np.bitwise_or should copy the mask.

    Expected: result.mask equals the original mask array (copy), not raising.
    Buggy behavior: TypeError due to bitwise_or(int, NoneType).
    """
    print("[test] mask * scalar with handle_mask=np.bitwise_or")
    array, mask = _make_data()
    nref_mask = NDDataRef(array, mask=mask)

    result = nref_mask.multiply(1.0, handle_mask=np.bitwise_or)
    assert result.mask is not None, "Result mask should exist when one operand had a mask"
    np.testing.assert_array_equal(result.mask, mask)
    assert result.mask is not mask, "Result mask should be a copy, not the same object"
    print("[ok] mask propagated correctly for scalar multiplication")


def test_mask_propagation_with_nomask_operand():
    """Reproduce: mask * no-mask with handle_mask=np.bitwise_or should copy the mask.

    Expected: result.mask equals the original mask array (copy), not raising.
    Buggy behavior: TypeError due to bitwise_or(int, NoneType).
    """
    print("[test] mask * NDDataRef(no mask) with handle_mask=np.bitwise_or")
    array, mask = _make_data()
    nref_mask = NDDataRef(array, mask=mask)
    nref_nomask = NDDataRef(array)

    result = nref_mask.multiply(nref_nomask, handle_mask=np.bitwise_or)
    assert result.mask is not None, "Result mask should exist when one operand had a mask"
    np.testing.assert_array_equal(result.mask, mask)
    assert result.mask is not mask, "Result mask should be a copy, not the same object"
    print("[ok] mask propagated correctly for masked * no-mask multiplication")
