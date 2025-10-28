"""
Test: Basic minversion functionality with purely numeric versions.
This MUST PASS on both original and fixed code.
"""
from types import ModuleType
from astropy.utils import minversion


def test_basic_minversion_numeric():
    """Validate simple >= checks with numeric versions only."""
    m = ModuleType(str("numeric_module"))
    m.__version__ = '0.12.2'

    print("Checking that 0.12.2 >= 0.12 is True")
    assert minversion(m, '0.12') is True

    print("Checking that 0.12.2 >= 1 is False")
    assert minversion(m, '1') is False

    print("PASS: Basic numeric minversion checks")
