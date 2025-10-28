"""
Happy path test: Validate existing InheritDocstrings behavior for methods.

This test MUST PASS on both the original and the fixed code. It ensures the
metaclass still copies docstrings for overridden methods without their own
__doc__.
"""

from astropy.utils.misc import InheritDocstrings


def test_method_docstring_is_inherited():
    """Ensure method docstrings are inherited for overridden methods."""

    print("[START] Validating method docstring inheritance (happy path)")

    class Base(metaclass=InheritDocstrings):
        def run(self):
            "Run the base implementation"
            return "base"

    class Child(Base):
        def run(self):  # no docstring; should inherit from Base
            return "child"

    expected = "Run the base implementation"
    actual = Child.run.__doc__

    print("Expected doc:", repr(expected))
    print("Actual doc:", repr(actual))

    assert actual == expected, "Method docstring should be inherited from base"

    print("[PASS] Happy path test completed")
