"""
Happy-path tests for NDDataRef arithmetic mask handling.
These should PASS on both buggy and fixed code to guard existing functionality.
"""
import numpy as np
import sys, os
sys.path.insert(0, os.getcwd())
from astropy.nddata import NDDataRef


def test_no_mask_operands_remain_nomask():
    """When neither operand has a mask, result mask should be None."""
    print("[test] no-mask * no-mask -> mask is None")
    arr = np.array([[1, 2], [3, 4]])
    a = NDDataRef(arr)
    b = NDDataRef(arr)
    r1 = a.multiply(2.0, handle_mask=np.bitwise_or)
    r2 = a.multiply(b, handle_mask=np.bitwise_or)
    assert getattr(r1, 'mask', None) is None
    assert getattr(r2, 'mask', None) is None
    print("[ok] no mask preserved for scalar and NDDataRef operations")


def test_mask_or_with_two_masks():
    """When both operands have masks, np.bitwise_or should combine them element-wise."""
    print("[test] mask * mask with handle_mask=np.bitwise_or")
    arr = np.array([[1, 2], [3, 4]])
    mask1 = np.array([[0, 1], [2, 0]], dtype=int)
    mask2 = np.array([[4, 0], [1, 8]], dtype=int)
    a = NDDataRef(arr, mask=mask1)
    b = NDDataRef(arr, mask=mask2)
    res = a.multiply(b, handle_mask=np.bitwise_or)
    expected = np.bitwise_or(mask1, mask2)
    np.testing.assert_array_equal(res.mask, expected)
    print("[ok] masks combined correctly using bitwise_or")
