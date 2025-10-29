"""Library Reference.

https://docs.python.org/3.8/library/functions.html#built-in-functions

abs()       delattr()   hash()      memoryview  set()
all()       dict()      help()      min()       setattr()
any()       dir()       hex()       next()      slice()
ascii()     divmod()    id()        object()    sorted()
bin()       enumerate() input()     oct()       staticmethod()
bool()      eval()      int()       open()      str()
breakpoint  exec()      isinstance  ord()       sum()
bytearray   filter()    issubclass  pow()       super()
bytes()     float()     iter()      print()     tuple()
callable()  format()    len()       property()  type()
chr()       frozenset() list()      range()     vars()
classmethod getattr()   locals      repr()      zip()
compile()   globals()   map()       reversed()  __import__()
complex()   hasattr()   max()       round()
"""


def test_math_builtins():
    """Test math builtins."""
    # abs
    assert 10.0 == abs(-1e1)
    assert 1 == abs(1j)
    # mod
    # pylint: disable-next=unnecessary-dunder-call
    assert 7 % 3 == int(7).__mod__(3)
    assert divmod(7, 3) == (7 // 3, 7 % 3)
    # pow
    pow_i = pow(2, 3)
    assert 8 == pow_i
    assert isinstance(pow_i, int)
    pow_f = pow(2, -2)
    assert isinstance(pow_f, float)
    assert 0.25 == pow_f
    # round
    # values are rounded to the closest multiple of 10
    # to the power minus n digits
    # if two multiples are equally close,
    # rounding is done toward the even choice
    # (so, for example, both round(0.5) and round(-0.5) are 0,
    # and round(1.5) is 2)
    assert 2 == round(1.5)
    assert 0 == round(0.5)
    assert 0 == round(-0.5)
    assert 1.33 == round(1.3333, 2)


def test_collection_builtins():
    """Test collection builtins."""
    # all
    assert all([True, True]) is True
    assert all([]) is True
    assert all([True, False]) is False
    # any
    assert any([False, True]) is True
    assert any([]) is False
    assert any([False, False]) is False
    # ascii
    assert "'a\\nb'" == ascii("a\nb")
    assert "b'\\x00\\x00\\x00'" == ascii(bytes(3))
    # zip
    assert list(zip((0, 1, 2), (0, 1, 4))) == [(x, x*x) for x in range(3)]
