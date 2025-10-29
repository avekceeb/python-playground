"""Test generators."""

from unittest import TestCase

# Generator expression
# (x*2 for x in range(256))
# List comprehension
# [x*2 for x in range(256)]

# asynchronous generator function
# async def agen():
#     yield 123


def test_generator():
    """Test generator."""
    def generator_123():
        for n in (1, 2, 3):  # pylint: disable=use-yield-from
            yield n
    # using in 'in'
    acc = 0
    for i in generator_123():
        acc += i
    assert 6 == acc
    # check exhausted
    g = generator_123()
    next(g)
    next(g)
    assert 3 == next(g)
    for _ in g:
        # pylint: disable-next=broad-exception-raised
        raise Exception('Iterator is already exhausted!')
    with TestCase().assertRaises(StopIteration) as _:
        next(g)
