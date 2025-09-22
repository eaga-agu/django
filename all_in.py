import sys


def get_item(dict: dict, target: str):
    """
    Returns the value in the dictionary where the key matches the
    target string, case-insensitively.

    Args:
        dict (dict): Dictionary to search.
        target (str): The key to match.

    Returns:
        str or None: The matching value, or None if not found.
    """
    for key, item in dict.items():
        if key.upper() == target.upper():
            return item
    return None


def get_key(dict: dict, target: str):
    """
    Returns the key in the dictionary where the value matches the
    target string, case-insensitively.

    Args:
        dict (dict): Dictionary to search.
        target (str): The value to match.

    Returns:
        str or None: The matching key, or None if not found.
    """
    for key, item in dict.items():
        if item.upper() == target.upper():
            return key
    return None


def print_state_or_capital_city(findstr: str):
    """
    Prints a message indicating whether the input is a state or
    a capital city, and displays the corresponding pair.

    Args:
        findstr (str): User input to evaluate.
    """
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

    value = get_item(states, findstr)
    key = get_key(capital_cities, findstr)

    if value:
        print(capital_cities.get(value),
              "is the state of", get_key(states, value))
    elif key:
        print(capital_cities.get(key), "is the capital of",
              get_key(states, key))
    else:
        print(findstr, "is neither a capital city nor a state")


def main(argv):
    """
    Main function to process command-line input and identify each
    entry as a state or capital city.

    Args:
        argv (list): Command-line arguments.
    """
    assert len(argv) == 2, exit(1)
    assert len(argv[1].split(",,")) == 1, exit(1)
    tokens = sys.argv[1].split(",")

    for token in tokens:
        print_state_or_capital_city(token)


if __name__ == '__main__':
    main(sys.argv)
