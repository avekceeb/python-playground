#!/usr/bin/python3
# -*- coding: utf8 -*-

"""Arithmetic tests."""


class SpecialNumber:
    """Bunch of magic (special) methods overrides."""

    def __init__(self, n=0):
        """Run ctor."""
        self.val = n

    # Arithmetic + - *
    def __add__(self, other):
        return self.val + other

    def __sub__(self, other):
        return self.val - other

    def __mul__(self, other):
        return self.val * other

    def __truediv__(self, other):
        return self.val / other

    def __floordiv__(self, other):
        """//."""
        return self.val // other

    def __matmul__(self, other):
        """Do matrix multiplication pep-0465."""
        return self.val * other

    # Modulo
    def __mod__(self, other):
        return self.val % other

    def __rmod__(self, other):
        return other % self.val

    def __imod__(self, other):
        self.val %= other
        return self

    def __divmod__(self, other):
        return self.val // other, self.val % other

    # Power
    def __pow__(self, power, modulo=None):
        p = self.val ** power
        if modulo:
            p %= modulo
        return p

    # Bitwise
    def __lshift__(self, other):
        return self.val << other

    def __rshift__(self, other):
        return self.val >> other

    def __and__(self, other):
        return self.val & other

    def __xor__(self, other):
        return self.val ^ other

    def __or__(self, other):
        return self.val | other

    def __abs__(self):
        return self.val if self.val >= 0 else -self.val

    def __int__(self):
        return int(self.val)

    def __float__(self):
        return float(self.val)

    def __complex__(self):
        return self.val + self.val * 1j

    def __ceil__(self):
        return self.val  # ???

    def __floor__(self):
        return self.val  # ???

    def __round__(self, n=None):
        return self.val
    # object.__rdivmod__(self, other)
    # object.__rpow__(self, other[, modulo])
    # object.__rlshift__(self, other)
    # object.__rrshift__(self, other)
    # object.__rand__(self, other)
    # object.__rxor__(self, other)
    # object.__ror__(self, other)
    # object.__radd__(self, other)
    # object.__rsub__(self, other)
    # object.__rmul__(self, other)
    # object.__rmatmul__(self, other)
    # object.__rtruediv__(self, other)
    # object.__rfloordiv__(self, other)

    # object.__iadd__(self, other)
    # object.__isub__(self, other)
    # object.__imul__(self, other)
    # object.__imatmul__(self, other)
    # object.__itruediv__(self, other)
    # object.__ifloordiv__(self, other)
    # object.__imod__(self, other)
    # object.__ipow__(self, other[, modulo])
    # object.__ilshift__(self, other)
    # object.__irshift__(self, other)
    # object.__iand__(self, other)
    # object.__ixor__(self, other)
    # object.__ior__(self, other)

    # object.__neg__(self)
    # object.__pos__(self)
    # object.__abs__(self)
    # object.__invert__(self)
    # object.__int__(self)¶
    # object.__float__(self)
    # object.__index__(self)
    # object.__round__(self[, ndigits])
    # object.__trunc__(self)
    # object.__floor__(self)
    # object.__ceil__(self)


def test_arithmetic_special_functions():
    """Test SpecialNumber."""
    assert 1 == abs(SpecialNumber(-1))
    assert 1 == SpecialNumber(7) % 3  # __mod__
    assert 1 == 7 % SpecialNumber(3)  # __rmod__
    assert 1 == SpecialNumber(7) % SpecialNumber(3)
    s = SpecialNumber(7)
    s %= 3  # __imod__
    assert s.val == 1


def test_conversions():
    """Test num conv."""
    assert isinstance(1 + .3 + 2j, complex)
    assert isinstance(1 + 1.0, float)
    assert isinstance(1 + 1, int)
