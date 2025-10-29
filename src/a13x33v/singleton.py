#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""Singeton."""

from enum import Enum
from typing import Any


class StringEnum(Enum):
    """String Enum."""

    def __lt__(self, other):
        """Sort by orfer."""
        return self.value < other.value

    @classmethod
    def getall(cls) -> list[str]:
        """Get all strings."""
        return [str(x.value) for x in cls]


class Singleton(type):
    """Singleton."""

    __instances: dict[Any, Any] = {}

    def __call__(cls, *args: Any, **kwargs: Any) -> Any:
        """Instantiante singleton."""
        if cls not in cls.__instances:
            cls.__instances[cls] = \
                super(Singleton, cls).__call__(*args, **kwargs)
        return cls.__instances[cls]
