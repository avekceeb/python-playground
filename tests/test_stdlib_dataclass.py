"""Test dataclass."""

from dataclasses import dataclass, field
from typing import List  # for 3.8-


@dataclass
class Item:
    """Item."""

    x: int = 0
    y: int = 0
    z: int = field(repr=False, default=10)


@dataclass
class A:
    """A."""

    a: int
    b: str = 'x'
    items: List[Item] = field(default_factory=list)


def test_dataclass():
    """Test dataclass."""
    x = Item()
    assert x.x == 0
    assert x.z == 10
    # __str__ generated automatically for dataclass
    assert str(x) == "Item(x=0, y=0)"
    a, b = A(a=1, b='2'), A(a=1, b='2')
    assert a == b
    assert a.items == []
    assert "A(a=1, b='2', items=[])" == str(a)
