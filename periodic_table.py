from dataclasses import dataclass, field
import os


@dataclass
class Element:
    """
    Represents a chemical element in the periodic table.

    Attributes:
        number (int): Atomic number of the element.
        position (int): Position in the periodic structure.
        name (str): Full name of the element.
        sort_name (str): Symbol of the element (e.g., H, He).
        molar (float): Molar mass of the element.
        style (str): CSS class for HTML rendering.
        electron (list): List of electron shell values.
    """
    number: int
    position: int
    name: str
    sort_name: str
    molar: float
    style: str = field(init=False)
    electron: list = field(init=False)

    def get_number(self):
        return self.number

    def set_electron(self, electron):
        self.electron = electron

    def get_electron(self):
        return self.electron

    def get_style(self):
        return self.style

    def set_style(self, style):
        self.style = style

    def get_html_element(self):
        cell_data = f"""
            <td class="element {self.style}">
                <h4 >{self.name}</h4>
                <ul>
                    <li class="fontsize">No {self.number}</li>
                    <li class="fontsimbol">{self.sort_name}</li>
                    <li class="fontsize">{self.molar}</li>
                    <li class="fontsize"><span class="bold">Electron</span>
                        <span class="line">
                            {", ".join(map(str, self.electron))}
                        </span>
                    </li>
                </ul>
            </td>"""

        return cell_data.format(name=self.name.strip(),
                                number=self.number,
                                sort_name=self.sort_name.strip(),
                                molar=self.molar)


def generate_css():
    """
    Creates the 'periodic_table.css' file containing base styles
    for the periodic table HTML. Includes layout, font sizes, and
    color schemes for different element categories.
    """
    f = open("periodic_table.css", "w")
    css = """/* estilos.css */
    h4{
       font-size:10px;
    }
    table {
      border-collapse: collapse;
      margin: 20px auto;
    }
    td {
      border: 1px solid #333;
      width: 80px;
      height: 60px;
      text-align: center;
      vertical-align: middle;
      font-family: Arial, sans-serif;
    }
    .empty {
      border: none;
    }
    .element {
      background-color: #dceeff;
      transition: background-color 0.8s ease;
      margin: 0 auto;
    }
    ul {
        list-style: none;
        display: inline;
        padding: 0;
        margin: 0;
    }
    .fontsize{
        font-size:10px;
    }
    .fontsimbol{
        font-size: 30px;
        font-weight: 700;
    }
    .zoom {
        transition: background-color 0.8s ease;
        width: 5%;
        height: 5%;
        margin: 0 auto;
    }
    .line{
        display:block;
    }
    .bold{
        font-weight: bold;
    }
    .element:hover {
        transform: scale(1.5);
        background-color: blue
    }
    ul{
        list-style: none;
        display: inline;
    }
    .emclass {
        font-size: 0.55em
    }
    .element.nometalre{background-color:#e2eeff;}
    .element.alcaline {background-color:#d8f8ff;}
    .element.alcalineT{background-color:#ffe7e7;}
    .element.gasnobel {background-color:#ffe7eb;}
    .element.metaiodes {background-color:#fef7e0;}
    .element.metal{background-color:#d6f9e8;}
    .element.desco{background-color:#e7e7ea;}
    .element.transi{background-color:#f3e8fd;}
    """
    f.write(css)
    f.close()


def get_style(element: Element) -> str:
    """
    Returns a style category name for the element based on
    its atomic number.

    Args:
        element (Element): The element instance to classify.

    Returns:
        str: Style key (e.g., 'gasnobel', 'transi') or empty
        string if not matched.
    """
    style = {
        "gasnobel": [2, 10, 18, 36, 54, 86],
        "transi": list(range(21, 31)) + list(range(39, 49)) +
        list(range(72, 81)) + list(range(104, 109)),
        "nometalre": list(range(1, 2)) + list(range(6, 10)) +
        list(range(15, 18)) + list(range(34, 36)) + list(range(53, 54)),
        "metaiodes": [5, 14, 32, 33, 51, 52],
        "alcalineT": [4, 12, 20, 38, 56, 88],
        "alcaline": [3, 11, 19, 37, 55, 87],
        "metal": [13, 31, 49, 50] + list(range(81, 86)),
        "desco": list(range(109, 119))
    }
    for key, style_list in style.items():
        if int(element.get_number()) in style_list:
            return key
    return ""


def get_elements(file_name: str) -> list:
    """
    Reads element data from 'periodic_table.txt' and returns a list
    of Element objects. Parses element attributes, electron
    configuration, and assigns style classes.
    Args:
        file_name str: The file name with periodic data.
    Returns:
        list: List of initialized Element instances.
    """
    try:
        list_elements = []
        with open(file_name, 'r') as archivo:
            for linea in archivo:
                element = [x for x in linea.strip().split('=')]
                data_element = element[1].split(",")
                data_elec = data_element[4]
                electron_num = list(map(int, data_elec.split(":")[1].split()))
                element_data = Element(data_element[1].split(":")[1],
                                       data_element[1].split(":")[1],
                                       element[0],
                                       data_element[2].split(":")[1],
                                       data_element[3].split(":")[1])
                element_data.set_electron(electron_num)
                element_data.set_style(get_style(element_data))
                list_elements.append(element_data)
        return list_elements
    except FileNotFoundError:
        print(f'No such file or directory: {file_name}')
        exit(1)


def generate_tr(index: int) -> str:
    """
    Returns an HTML row break tag to start a new table row.

    Args:
        index (int): Unused index, included for compatibility.

    Returns:
        str: HTML string '</tr><tr>'.
    """
    return ("</tr><tr>")


def generate_colspan(colspan: int):
    """
    Returns an HTML cell with a colspan to fill empty space
    in the table layout.

    Args:
        colspan (int): Number of columns to span.

    Returns:
        str: HTML string for an empty <td> cell.
    """
    return (f'<td class="empty" colspan="{colspan}"></td>')


def get_html_schema() -> str:
    """
    Returns the full HTML document template containing a table
    body placeholder and link to the CSS file.

    Returns:
        str: HTML string with placeholders for dynamic content.
    """
    html = """
        <!DOCTYPE html>
        <html lang='en'>
        <head>
            <meta charset='UTF-8'>
            <meta name='viewport' content='width=device-width,\
                initial-scale=1.0'>
            <title>Periodic Table</title>
            <link rel='stylesheet' href='periodic_table.css'>
        </head>
        <body>
            <table>
                <tbody>
                {body}
                </tbody>
            </table>
        </body>
        </html>
        """
    return html


def generate_html(elements: list) -> str:
    """
    Builds the body of the periodic table in HTML using
    the list of Element objects.

    Args:
        elements (list): List of Element instances.

    Returns:
        str: HTML string representing the periodic table.
    """
    list_cols = {1: 16, 4: 10, 12: 10, 56: 1, 88: 1}
    index2 = 1
    html = "<tr>"
    for index, element in enumerate(elements):
        index += 1
        tr = ""
        html += tr+element.get_html_element()
        if int(element.get_number()) in list_cols:
            html += generate_colspan(list_cols[int(element.get_number())])
            index2 += list_cols[int(element.get_number())]
        if index2 % 18 == 0:
            index2 = 1
            if (len(elements) > index):
                html += generate_tr(index2)
        else:
            index2 += 1
    html += "</tr>"
    return html


def main():
    html_file = "periodic_table.html"
    periodic_file_name = 'periodic_table.txt'
    elements = get_elements(periodic_file_name)
    if len(elements) > 0:
        try:
            html = generate_html(elements)
            f = open(html_file, "w")
            f.write(get_html_schema().format(body=html))
            generate_css()
            f.close()
        except FileNotFoundError:
            print(f"The file '{html_file}' does not exist.")
        except KeyError:
            print("No exist key on html body")
            os.remove(html_file)
        except PermissionError:
            print("You do not have permission to delete this file.")


if __name__ == '__main__':
    main()
