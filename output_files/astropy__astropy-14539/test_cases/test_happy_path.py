"""
Happy path tests that should pass on both original and fixed code.
- Verify FITSDiff works for 'P*' VLA columns (32-bit descriptors), which the original code handles.
- Also verify a simple ImageHDU self-compare.
"""
import os
import numpy as np
from astropy.io import fits


def test_fitsdiff_vla_pd_self_compare(tmp_path):
    # Variable-length array with 32-bit descriptors (handled in original code)
    col = fits.Column(name='a', format='PD', array=[[1.0, 2.0], [3.0]])
    hdu = fits.BinTableHDU.from_columns([col])
    fn = tmp_path / 'happy_pd.fits'
    hdu.writeto(fn, overwrite=True)

    print(f"Created test FITS with VLA 'PD': {fn} (size={os.path.getsize(fn)} bytes)")
    fd = fits.FITSDiff(str(fn), str(fn))
    print(fd.report())
    assert fd.identical is True
    print("PASS: FITSDiff self-compare for 'P*' VLA columns is identical.")


def test_fitsdiff_image_self_compare(tmp_path):
    # Simple image self-compare should always be identical
    data = np.arange(12, dtype=np.float32).reshape(3, 4)
    hdu = fits.PrimaryHDU(data=data)
    fn = tmp_path / 'happy_image.fits'
    hdu.writeto(fn, overwrite=True)

    print(f"Created simple image FITS: {fn} (size={os.path.getsize(fn)} bytes)")
    fd = fits.FITSDiff(str(fn), str(fn))
    print(fd.report())
    assert fd.identical is True
    print("PASS: FITSDiff image self-compare is identical.")
