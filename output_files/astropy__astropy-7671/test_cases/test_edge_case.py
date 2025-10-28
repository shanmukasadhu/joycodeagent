"""
Test: Edge cases close to the problem but not triggering the TypeError.
We test both inclusive=False behavior and using a dotted version path
pointing to a nested attribute.
This MUST PASS on both original and fixed code.
"""
import sys
from types import ModuleType
from astropy.utils import minversion


def test_inclusive_flag_and_dotted_version_path():
    """
    Use inclusive=False and a dotted version path pointing to a nested attribute.
    """
    # Prepare a real module in sys.modules so resolve_name can find dotted path
    pkg = ModuleType(str("dummy_pkg_for_minversion"))
    class Info:  # simple container for version
        pass
    pkg.info = Info()
    pkg.info.version = '2.0.0'
    sys.modules[pkg.__name__] = pkg

    print("Checking inclusive=False returns False when versions are equal")
    assert minversion(pkg, '2.0.0', inclusive=False, version_path='info.version') is False

    print("Checking inclusive=True returns True when versions are equal")
    assert minversion(pkg, '2.0.0', inclusive=True, version_path='info.version') is True

    print("PASS: Edge case checks for inclusive flag and dotted version path")
