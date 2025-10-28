"""
Test: Reproduce the reported minversion bug where LooseVersion raises a
TypeError for comparisons like '1.14.3' vs '1.14dev'.
This MUST fail on original code (raises TypeError underneath) and PASS after the fix
by returning True.
"""
from types import ModuleType
from astropy.utils import minversion


def test_minversion_dev_with_patch_release():
    """Reproduce the bug comparing '1.14.3' >= '1.14dev'."""
    print("Creating dummy module with __version__='1.14.3'")
    dummy = ModuleType(str("dummy_mod_for_minversion"))
    dummy.__version__ = '1.14.3'

    print("Calling minversion(dummy, '1.14dev') -- should return True without error")
    # On broken code this triggers distutils LooseVersion TypeError; on fixed code it is True
    assert minversion(dummy, '1.14dev') is True
    print("PASS: minversion handled 'dev' comparison without TypeError")
