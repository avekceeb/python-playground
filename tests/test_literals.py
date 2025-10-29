"""Language Reference 2.4. Literals.

https://docs.python.org/3.8/reference/lexical_analysis.html#literals
"""

# pylint: skip-file


def test_format_string_literals():
    """Test format strings."""
    s = "Test"
    assert "'Test'" == F"{s!r}"
    assert "'Test'" == F"{repr(s)}"
    # width=6 precision=4
    assert ' 5.556' == f'{5.55555555:{6}.{4}}'
    from datetime import datetime
    assert '23-12-1973' == \
           f'{datetime(year=1973, month=12, day=23):%d-%m-%Y}'
    assert '0x400' == f"{1024:#0x}"
    assert "s = 'Test'" == f'{s = }'
    # pad 6 symbols: "Test__"
    assert "s = Test  " == f"{s = :6}"
    assert "s = 'Test'  " == f"{s = !r:8}"

    # raw string literals
    assert r"\uFFFF" != "\uFFFF"
    assert r'\n' == '\\n'
    # bytes literal
    assert b'ok' != 'ok'

    # string literals concatenation
    assert "12" '34' == '1234'
    assert (
        "1"
        '2'
        f'{3}'
    ) == '123'
    # \N{name} Character named name in the Unicode database
    # \uxxxx   Character with 16-bit hex value xxxx
    # \Uxxxxxxxx Character with 32-bit hex value xxxxxxxx


def test_numeric_literals():
    """Test nummeric literals."""
    assert 1_000_000 == 1000000
    assert 0b1111 == 0xf
    assert 0o17 == 15
    assert 0b1_1111 == 0x1f
    assert 1.2_3_4e-2 == 0.01234
    assert 1.0e2j == 100.0J
