def print_data(numbers: list):
    """
    Prints each number in the provided list.

    If the list is empty, the program will raise an assertion error and
    exit.

    Parameters:
        numbers (list): A list of string elements to be printed.
    """
    try:
        assert len(numbers) > 0, "No data to print"
        for number in numbers:
            print(number)
    except AssertionError as e:
        print(f'AssertError: {e}')
        exit(1)


def open_and_file():
    """
    Opens 'numbers.txt' and processes its contents.

    Reads the file line by line, splits the last line by commas into a list,
    and sends it to print_data. Exits if file not found.
    """
    try:
        file_name = 'numbers.txt'
        with open(file_name, 'r') as archivo:
            for linea in archivo:
                numbers = [x for x in linea.strip().split(',')]
            print_data(numbers)
    except FileNotFoundError:
        print(f'No such file or directory: {file_name}')
        exit(1)


if __name__ == '__main__':
    open_and_file()
