"""Test expressions."""

from sys import version_info


def test_comprehensions():
    """Test expressions."""
    # list
    assert ['0x00', '0x02', '0x04', '0x06'] == \
           [f'{x:#04x}' for x in range(8) if x % 2 == 0]
    # dict
    assert {str(x): x for x in range(3)} == \
           {'0': 0, '1': 1, '2': 2}
    # set
    # pylint: disable-next=unnecessary-comprehension
    assert {x for x in [1, 1, 2, 1, 2]} == \
           {1, 2}


def test_assignment_expressions():
    """Test operator `:=` assign to variables within an expression.

    https://www.python.org/dev/peps/pep-0572/
    """
    if version_info[:2] < (3, 8):
        return
    assert [v := 5, v + 1, v + 2] == [5, 6, 7]
    assert v == 5
    # pylint: disable-next=unnecessary-direct-lambda-call
    (lambda: (x := 5, y := x))()  # noqa: F841
    if (x := [1, 2]) is not None:
        x[0] += 1
    assert x == [2, 2]
    assert isinstance(z := 3, int)
    assert z == 3
