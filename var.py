def object_type(object: any):
    """
    Prints the type of the given object.

    Parameters:
        object (any): The object whose type is to be displayed.

    Output:
        Prints a message showing the object and its type.
    """
    print(f"{object} has a type: {type(object)}")


def my_var():
    """
    Demonstrates the use of the object_type function by passing various
    data types and printing their types.
    """
    object_type(42)
    object_type("42")
    object_type("quarante-deux has")
    object_type(42.0)
    object_type(True)
    object_type([42])
    object_type({42: 42})
    object_type((42,))
    object_type(set())


if __name__ == '__main__':
    my_var()
