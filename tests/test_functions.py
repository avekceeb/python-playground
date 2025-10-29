"""Test functions."""


def test_decorator():
    """Test decorator."""
    def uppercase(function):
        return lambda arg: function(arg).upper()

    def wrap(function):
        return lambda txt: f'[{function(txt)}]'

    def wrap_encore(function):
        return lambda txt: f'<{function(txt)}>'

    @wrap_encore
    @wrap
    @uppercase
    def process_text(txt):
        return txt

    assert '<[HELLO]>' == process_text('hello')


def test_vararg():
    """Test vararg."""
    def vararg(*args, **kwargs):
        # pylint: disable-next=unidiomatic-typecheck
        assert tuple == type(args)
        # pylint: disable-next=unidiomatic-typecheck
        assert dict == type(kwargs)
        kwargs_keys = list(kwargs.keys())
        kwargs_keys.sort()
        return ('-'.join(args),
                '+'.join([f'{k}={kwargs[k]}' for k in kwargs_keys]))
    assert ('1-2', 'a=A+b=B') == vararg('1', '2', a='A', b='B')
