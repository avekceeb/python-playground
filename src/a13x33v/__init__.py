#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""Helpers module."""

from .memoize import Memoized
from .singleton import Singleton

__all__: list[str] = ['Memoized', 'Singleton']
__version__: str = "0.0.1"
