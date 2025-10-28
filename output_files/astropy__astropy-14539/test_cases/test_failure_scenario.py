"""
Test that reproduces the reported FITSDiff VLA bug with 64-bit descriptors (format starting with 'Q').
Expected behavior: FITSDiff should report identical=True when comparing a file to itself.
On the original buggy code, this test triggers a failure (likely an error) due to improper handling of 'Q*' VLA formats.
"""
import os
from astropy.io import fits


def test_fitsdiff_vla_qd_self_compare(tmp_path):
    """Reproduce the bug using a VLA column with 64-bit descriptors (e.g., 'QD')."""
    # Build a table with a variable-length array column using 'QD' format
    col = fits.Column(name='a', format='QD', array=[[0.0], [0.0, 0.0]])
    hdu = fits.BinTableHDU.from_columns([col])
    fn = tmp_path / 'diffbug_qd.fits'
    hdu.writeto(fn, overwrite=True)

    print(f"Created test FITS with VLA 'QD': {fn} (size={os.path.getsize(fn)} bytes)")

    # On fixed code: identical should be True.
    # On buggy code: constructing FITSDiff raises or yields differences.
    fd = fits.FITSDiff(str(fn), str(fn))
    print(fd.report())
    assert fd.identical is True, "Comparing a file to itself must be identical for VLA columns with 'Q*' formats"
    print("PASS: FITSDiff correctly handles 'Q*' VLA columns when comparing to self.")
