"""
Edge case test: Subclass property defines its own docstring.

This test MUST PASS on both original and fixed code. It verifies that when a
subclass property supplies its own docstring, InheritDocstrings does not
override it with the base class docstring.
"""

from astropy.utils.misc import InheritDocstrings


def test_property_with_own_docstring_is_preserved():
    """Ensure subclass property docstring remains as defined on the subclass."""

    print("[START] Validating property docstring preservation (edge case)")

    class Base(metaclass=InheritDocstrings):
        @property
        def value(self):
            "Base property documentation"
            return 1

    class Child(Base):
        @property
        def value(self):  # has its own docstring; should NOT be replaced
            "Child property documentation"
            return 2

    expected = "Child property documentation"
    actual = Child.value.__doc__

    print("Expected doc:", repr(expected))
    print("Actual doc:", repr(actual))

    assert actual == expected, (
        "Edge case: subclass property docstring should be preserved"
    )

    print("[PASS] Edge case test completed")
