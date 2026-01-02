¿Cuál es la forma correcta de escribir un doctest?

a)
def sum(a, b):
    """
    sum(4, 3)
    7

    sum(-4, 5)
    1
    """
    return a + b

b)
def sum(a, b):
    """
    >>> sum(4, 3)
    7
    >>> sum(-4, 5)
    1
    """
    return a + b

c)
def sum(a, b):
    """
    # >>> sum(4, 3)
    # 7
    # >>> sum(-4, 5)
    # 1
    """
    return a + b

d)
def sum(a, b):
    ###
    >>> sum(4, 3)
    7
    >>> sum(-4, 5)
    1
    ###
    return a + b