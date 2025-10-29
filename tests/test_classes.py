"""Test classes."""

# pylint: skip-file


def test_hiding_private():
    """Test private field."""
    class Hiding:
        def __init__(self):
            self.__x = 'initial x'

        @property
        def x(self):
            return self.__x

        @x.setter
        def x(self, val):
            self.__x = f'>>{val}<<'

        def access_x(self, val):
            # still we can set private __x without setter
            self.__x = val  # pylint: disable=protected-access

    x = Hiding()
    assert x.x == 'initial x'
    # private props not visible; '_Hiding__x' prop was created in init
    assert not hasattr(x, '__x')
    x.__x = 'new x'  # pylint: disable=protected-access
    assert x.x == 'initial x'
    # new prop __x has been created by x.__x = ..
    assert hasattr(x, '__x')
    x.x = 'change'  # works only with setter
    assert x.x == '>>change<<'
    x.access_x('via method')
    assert x.x == 'via method'


def test_multiple_inheritance():
    """Test multi-inherit."""
    class Good:
        def __init__(self, name):
            self.name = name

        def do(self):
            return f'good: {self.name}'

    class Bad:
        def __init__(self):
            self.name = 'any'

        def do(self):
            return f'bad: {self.name}'

    class Ugly:
        def do(self):
            return 'ugly: has no name'

    class Guy(Good, Bad, Ugly):
        def __init__(self, name):
            Good.__init__(self, name)
            Bad.__init__(self)
            Ugly.__init__(self)  # though no implicit __init__

    g = Guy('some guy')
    assert issubclass(Guy, Good)
    assert issubclass(Guy, (Good, Bad, Ugly))
    assert isinstance(g, Guy)
    assert isinstance(g, (Guy, Good, Bad, Ugly))
    assert g.name == 'any'  # because of inits order
    assert super(Guy, g).do() == 'good: any'  # because of Good, Bad order
    # do from Good as in MRO (method resolution order)
    assert g.do() == 'good: any'
    assert Guy.__mro__ == (Guy, Good, Bad, Ugly, object)
    assert Ugly.do(g) == 'ugly: has no name'
    assert hasattr(g, 'do')


def test_class_vars():
    """Test statics."""
    class Class:
        # these are 'class fields'
        # they are !== static fields (though they are very similar)
        x = 0  # immutable
        y = []  # mutable

    instance = Class()
    assert instance.x is Class.x
    # assign immutable via instance
    instance.x = 1
    assert instance.x == 1  # New prop 'x' created in instance
    assert Class.x == 0  # Class prop 'x' remains the same
    assert instance.x is not Class.x
    assert instance.x != Class.x
    # change mutable via instance
    instance.y.append(1)
    assert [1] == instance.y
    assert [1] == Class.y
    # assign mutable via instance
    instance.y = [2]
    assert [2] == instance.y
    assert [1] == Class.y
    # change via class
    Class.x = 3
    assert instance.x == 1  # remains the same
    assert Class.x == 3
    another_instance = Class()
    assert another_instance.x == 3  # updated value


def test_class_vars_inheritance():
    """Test statics."""
    class Parent:
        x = 0  # immutable
        y = []  # mutable

    class Child(Parent):
        x = 1
        y = [1]

    instance = Child()
    assert 0 == Parent.x
    assert [] == Parent.y
    assert 1 == Child.x
    assert [1] == Child.y
    assert 1 == instance.x
    assert [1] == instance.y


def test_functor():
    """Test functor."""
    class Functor:
        def __init__(self, start=0):
            self.value = start

        def __call__(self, *args, **kwargs):
            self.value += 1
            return self

    assert 3 == Functor()()()().value
    assert 12 == Functor(start=10)()().value


def test_slots():
    """Test slots."""
    # Note: Usage?
    class Monkey:
        __slots__ = ['tail']

    m = Monkey()
    assert '__dict__' not in dir(m)
    m.tail = True
    assert ['tail'] == m.__slots__


def test_metaclass():
    """Test metaclass.

    https://stackoverflow.com/questions/100003/what-are-metaclasses-in-python
    https://docs.python.org/3/reference/datamodel.html#object.__init__
    """

    class MetaClass(type):
        def __init__(cls, *args, **kwargs):
            super(MetaClass, cls).__init__(*args, **kwargs)

        def __new__(mcs, name, bases, attrs):  # noqa: N804
            # newcls.__mro__
            super_class = super(MetaClass, mcs)
            new_class = super_class.__new__(mcs, name, bases, attrs)
            return new_class

    class A(object, metaclass=MetaClass):
        pass

    a = A()
    assert type(a) is A
