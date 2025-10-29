"""Immutables.

https://stackoverflow.com/questions/4828080/how-to-make-an-immutable-object-in-python

Data model
https://docs.python.org/3/reference/datamodel.html

Every object has an identity, a type and a value.
An object’s identity never changes once it has been created;
you may think of it as the object’s address in memory.
The ‘is’ operator compares the identity of two objects;
the id() function returns an integer representing its identity.
"""

# pylint: skip-file


def test_int_immutability():
    """Test immutability."""
    # int, float, str,... tuple - immutable
    i = 1
    i1 = i
    assert i1 is i
    saved_id = id(i)
    i += 1  # new ref
    assert id(i) != saved_id
    assert i1 == 1  # but i1 keeps old ref
    assert i1 is not i
    assert id(i1) == saved_id


def test_str_immutability():
    """Test immutability."""
    s = 'string'
    s1 = s
    assert s1 is s
    saved_id = id(s)
    s += 'more'
    assert id(s) != saved_id
    assert s1 is not s


def test_class_instance_mutability():
    """Test mutability."""
    class Class:
        def __init__(self, i):
            self.i = i
    # user class instances - mutable
    c = Class(1)
    id_of_c = id(c)
    id_field = id(c.i)
    c1 = c  # this is not a copy
    assert c1 is c
    c.i += 1
    assert id_of_c == id(c)  # keeps same ref
    assert id_field != id(c.i)  # new ref
    assert c1.i == 2  # ref copy reflects changes
    assert id(c1.i) == id(c.i)


def test_list_mutability():
    """Test immutability."""
    # list, dict - mutable
    lst = [1]
    lst1 = lst
    saved_id = id(lst)
    lst.append(2)
    assert id(lst) == saved_id
    assert lst1 is lst
    lst = [1, 2]  # re-assignment!
    assert lst1 == lst  # same by value
    assert lst1 is not lst  # no longer equal
    assert lst1 == [1, 2]


def test_set_mutability():
    """Test immutability."""
    # set - mutable
    z = {1, 2, 3}
    z1 = z
    saved_id = id(z)
    z.remove(1)
    assert z is z1
    assert saved_id == id(z)
    assert z1 == {2, 3}  # z1 changed too
    # immutable containers: tuples and frozensets


def test_passing_parameters():
    """Test params."""
    # pylint: disable-next=unused-variable,unused-argument
    def change_arg(x):
        x = 100  # noqa: F841

    def change_arg_via_index(x):
        x[0] += 1

    i = 1
    change_arg(i)
    assert 1 == i
    a = [1]
    change_arg(a)
    assert [1] == a
    change_arg_via_index(a)
    assert [2] == a


def test_overload_new():
    """Test over new."""
    class Dog:
        def __init__(self):
            self.tail = 'dog'

    class CatMutant:
        def __new__(cls, *args, **kwargs):
            if 'dog' in kwargs:
                o = object.__new__(Dog)
                Dog.__init__(o)
                return o
            return object.__new__(CatMutant)

        def __init__(self):
            self.tail = 'cat'

    cat = CatMutant()  # regular Cat
    assert CatMutant == type(cat)
    assert 'cat' == cat.tail
    dogcat = CatMutant(dog=0)  # Dog-like Cat
    assert Dog == type(dogcat)
    assert 'dog' == dogcat.tail
