import sys


def find_dic(data_dic: dict, str_find: str) -> str:
    """
    Searches for a key in a dictionary where the value matches
    the provided string (case-insensitive, trimmed).

    Args:
        data_dic (dict): Dictionary to search.
        str_find (str): Value to find.

    Returns:
        str: Key corresponding to the matched value.

    Raises:
        KeyError: If no matching value is found.
    """
    for key, name in data_dic.items():
        if name.capitalize() == str_find.strip().capitalize():
            return key
    raise KeyError


def find_capital(capital: str) -> str:
    """
    Finds the U.S. state name that matches a given capital city.

    Args:
        capital (str): The capital city to look up.

    Returns:
        str: Name of the state or 'Unknown state' if not found.
    """
    result = "Unknown state"
    states = {
        "Oregon": "OR",
        "Alabama": "AL",
        "New Jersey": "NJ",
        "Colorado": "CO"
    }
    capital_cities = {
        "OR": "Salem",
        "AL": "Montgomery",
        "NJ": "Trenton",
        "CO": "Denver"
    }

    if len(capital) > 0:
        try:
            key_capital = find_dic(capital_cities, capital)
            result = find_dic(states, key_capital)
        except KeyError:
            pass

    return result


def main(argv):
    """
    Entry point: expects a state capital as a command-line argument
    and prints the corresponding state name.

    Args:
        argv (list): List of command-line arguments.
    """
    assert len(argv) == 2, exit(1)
    print(find_capital(argv[1]))


if __name__ == '__main__':
    main(sys.argv)
