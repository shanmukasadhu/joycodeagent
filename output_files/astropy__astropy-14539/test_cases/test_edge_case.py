"""
Edge case near the bug: zero-row table with 'Q*' VLA column should not trigger comparisons and must pass.
This validates stability of the fix for degenerate but valid inputs.
"""
import os
from astropy.io import fits


def test_fitsdiff_vla_qd_zero_rows(tmp_path):
    # Create a zero-row table with a 'QD' column. No data rows -> no comparison loops
    col = fits.Column(name='a', format='QD', array=[])
    hdu = fits.BinTableHDU.from_columns([col])
    fn = tmp_path / 'edge_qd_zero.fits'
    hdu.writeto(fn, overwrite=True)

    print(f"Created zero-row FITS with VLA 'QD': {fn} (size={os.path.getsize(fn)} bytes)")
    fd = fits.FITSDiff(str(fn), str(fn))
    print(fd.report())
    assert fd.identical is True
    print("PASS: Zero-row 'Q*' VLA table self-compare is identical.")
