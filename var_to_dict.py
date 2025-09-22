def var_to_dict() -> dict:
    """
    Converts a list of (name, year) tuples into a reversed and sorted.

    The function reverses the original list, builds a dictionary with years as
    keys and names as values, then returns it sorted in descending order year.

    Returns:
        dict: A dictionary where keys are years (as strings) and values names.
    """
    d = [('Hendrix', '1942'),
         ('Allman', '1946'),
         ('King', '1925'),
         ('Clapton', '1945'),
         ('Johnson', '1911'),
         ('Berry', '1926'),
         ('Vaughan', '1954'),
         ('Cooder', '1947'),
         ('Page', '1944'),
         ('Richards', '1943'),
         ('Hammett', '1962'),
         ('Cobain', '1967'),
         ('Garcia', '1942'),
         ('Beck', '1944'),
         ('Santana', '1947'),
         ('Ramone', '1948'),
         ('White', '1975'),
         ('Frusciante', '1970'),
         ('Thompson', '1949'),
         ('Burton', '1939')]

    f = {x[1]: x[0] for x in reversed(d)}
    new_dict = dict(sorted(f.items(), reverse=True))
    return new_dict


def print_dict() -> None:
    """
    Prints the dictionary returned by var_to_dict() line by line.

    Each line follows the format: 'year : name'.
    """
    dicc = var_to_dict()
    for k, v in dicc.items():
        print(f'{k} : {v}')


if __name__ == '__main__':
    print_dict()
