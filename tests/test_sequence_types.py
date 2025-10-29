"""Abstract Base Classes for Containers.

https://docs.python.org/3/library/collections.abc.html#module-collections.abc
Sequence Types — list, tuple, range
"""


def test_sequence():
    """Test sequence types."""
    # operations common for list, tuple and range
    for sequence in (list, tuple):
        seq = sequence((1, 2, 3))
        assert len(seq) == 3
        assert 2 in seq
        assert 4 not in seq
        seq = seq + sequence((4, 5))
        assert len(seq) == 5
        assert 4 in seq
        seq = seq * 2
        assert len(seq) == 10
        assert 4 in seq
        assert seq[0] == 1
        assert seq[3:5] == sequence((4, 5))
        assert seq[3:9:2] == sequence((4, 1, 3))
        assert min(seq) == 1
        assert max(seq) == 5
        assert seq.index(2) == 1
        assert seq.count(1) == 2


def test_immutable_sequence():
    """Test immutable seq."""
    for seq in (tuple(), range(1)):
        assert hash(seq) != 0
