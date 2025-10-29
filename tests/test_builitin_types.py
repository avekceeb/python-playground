"""https://docs.python.org/3.8/library/stdtypes.html#built-in-types.

principal built-in types are:
numerics
sequences
mappings
classes
instances
exceptions
"""

# pylint: skip-file


def test_singlevalue_types():
    """Test single-value types."""
    # None
    assert isinstance(None, object)
    assert 'NoneType' == None.__class__.__qualname__  # noqa: E711
    # NotImplemented
    assert isinstance(NotImplemented, object)
    assert 'NotImplementedType' == NotImplemented.__class__.__qualname__
    # Ellipis
    assert Ellipsis == ...  # name vs literal
    assert isinstance(Ellipsis, object)
    assert 'ellipsis' == Ellipsis.__class__.__qualname__


def test_numeric_types():
    """Test numerics."""
    import numbers  # Numeric abstract base classes
    assert isinstance(5, numbers.Number)
    assert isinstance(5, numbers.Integral)
    assert isinstance(True, numbers.Number)
    assert isinstance(True, numbers.Integral)
    assert isinstance(.1, (numbers.Number, numbers.Real))
    assert isinstance(1.0, numbers.Integral) is False
    # int - represent numbers in an unlimited range
    assert 'int' == (1).__class__.__qualname__
    assert isinstance(1, numbers.Integral)
    # Real ; float
    assert isinstance(1.0, numbers.Real)
    # Complex
    assert isinstance((1+1j), numbers.Complex)
    # Numeric objects are immutable; once created their value never changes
    five = 5
    id5 = id(five)
    five = 6
    assert id5 != id(five)


def test_bytes():
    """Test bytes."""
    assert isinstance(b'ok', bytes)
    assert isinstance(rb'ok', bytes)
    # creation
    assert b'12' == bytes([49, 50])  # TODO: encoding
    assert b'123' == bytes(range(49, 52))
    assert b'\x00\x00\x00' == bytes(3)
    # TODO: Copying via the buffer protocol: bytes(obj)
    dead_beef = bytes.fromhex('DEAD BEEF')
    assert b'\xde\xad\xbe\xef' == dead_beef
    assert 'dead_beef' == dead_beef.hex('_', 2)
    assert '0a0d' == B'\n\r'.hex()
    # immutable
    id_b = id(dead_beef)
    dead_beef = b'\xde\xad\xbe\xef'
    assert id_b != id(dead_beef)


def test_bytearray():
    """Test bytearray."""
    # same as 'bytes' but mutable and indexed
    assert b'' == bytearray()
    assert b'\x00\x00\x00' == bytearray(3)
    ba = bytearray(range(49, 52))
    assert b'123' == ba
    # mutable
    id_ba = id(ba)
    ba[1] = 48
    assert b'103' == ba
    assert id_ba == id(ba)

# def test_memoryview(self):
#     pass


def test_types_in_boolean_context():
    """Test boolean context."""
    from decimal import Decimal
    from fractions import Fraction

    class Truthy:
        pass

    class Falsy:
        def __bool__(self):
            return False

    class Empty:
        def __len__(self):
            return 0

    # all == True
    assert all([
        1, 0.1, 1j, True,
        'x', (1,), [1], {1}, {1: 1}, range(1),
        object(), Truthy()
    ])
    # all == False
    assert any([
        0, 0.0, 0j, False, None, Decimal(0), Fraction(0, 1), Falsy(),
        # len == 0
        '', tuple(), [], set(), {}, range(0), Empty()
    ]) is False
    # 'or' and 'and' return operand not bool!
    assert isinstance((Empty() or Empty()), Empty)
    # 'not' returns bool
    assert isinstance((not Empty()), bool)
