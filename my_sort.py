def main():
    """
    Sorts and prints musician names based on their birth years.

    This function defines a dictionary mapping musicians to their birth
    years (as strings), converts it into a list of tuples, and sorts it
    in ascending order by year using a simple bubble sort. Then it
    prints the names in the sorted order.
    """
    d = {
        'Hendrix': '1942',
        'Allman': '1946',
        'King': '1925',
        'Clapton': '1945',
        'Johnson': '1911',
        'Berry': '1926',
        'Vaughan': '1954',
        'Cooder': '1947',
        'Page': '1944',
        'Richards': '1943',
        'Hammett': '1962',
        'Cobain': '1967',
        'Garcia': '1942',
        'Beck': '1944',
        'Santana': '1947',
        'Ramone': '1948',
        'White': '1975',
        'Frusciante': '1970',
        'Thompson': '1949',
        'Burton': '1939',
    }

    # Convert dictionary items to a list of (name, year) tuples
    items = list(d.items())

    # Bubble sort based on birth year (as integers)
    for i in range(len(items)):
        for j in range(i + 1, len(items)):
            if int(items[i][1]) > int(items[j][1]):
                items[i], items[j] = items[j], items[i]

    # Rebuild the dictionary in sorted order
    ordenado = dict(items)

    # Print each musician's name in ascending birth year order
    for nombre, año in ordenado.items():
        print(f"{nombre}")


if __name__ == '__main__':
    main()
