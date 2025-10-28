"""
Test suite: Validates the reported bug in InheritDocstrings with properties.

This test MUST fail on the original code (where InheritDocstrings only checks
inspect.isfunction and ignores properties), and PASS after the fix that allows
properties to inherit docstrings.
"""

from astropy.utils.misc import InheritDocstrings


def test_property_docstring_is_inherited_from_base():
    """Reproduce the reported bug: property docstrings are not inherited.

    Base defines a property with a docstring; subclass overrides the property
    without its own docstring. Expected behavior (after fix): the subclass
    property's __doc__ should be inherited from the base.
    """

    print("[START] Reproducing InheritDocstrings property inheritance bug")

    class Base(metaclass=InheritDocstrings):
        @property
        def value(self):
            "Base property documentation"
            return 1

    class Child(Base):
        @property
        def value(self):  # no docstring here; should inherit from Base
            return 2

    expected = "Base property documentation"
    actual = Child.value.__doc__

    print("Expected doc:", repr(expected))
    print("Actual doc:", repr(actual))

    # This assertion should FAIL on the original code and PASS after the fix.
    assert actual == expected, (
        "Bug reproduction: subclass property did not inherit base docstring"
    )

    print("[PASS] Bug reproduction test completed (post-fix behavior)")
