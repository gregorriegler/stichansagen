from stichansagen import Stichansagen, rounds_for, is_input, parse_input
from cells import cell_html, total_html
from js import window, document, location, URLSearchParams
from pyodide.ffi.wrappers import add_event_listener


output = document.getElementById("output")
game_container = document.getElementById("game")
keypad = document.getElementById("keypad")

queryString = URLSearchParams.new(location.search)
players = queryString.getAll("p")
game = Stichansagen(rounds=rounds_for(queryString.get("mode")), players=players)
if(queryString.get("inputs")):
    game.load(queryString.get("inputs"))

def create_table(headers, rows):
    table = document.createElement("table")
    table.style.borderCollapse = "collapse"

    thead = document.createElement("thead")
    header_row = document.createElement("tr")
    for header in headers:
        th = document.createElement("th")
        th.textContent = header
        header_row.appendChild(th)
    thead.appendChild(header_row)
    table.appendChild(thead)

    tbody = document.createElement("tbody")
    for row_idx, row in enumerate(rows):
        is_total = row_idx == len(rows) - 1
        tr = document.createElement("tr")
        for col_idx, cell in enumerate(row):
            td = document.createElement("td")
            if(col_idx == 0):
                td.textContent = str(cell)
            elif(is_total):
                td.innerHTML = total_html(str(cell))
            else:
                td.innerHTML = cell_html(str(cell))
            tr.appendChild(td)
        tbody.appendChild(tr)
    table.appendChild(tbody)

    return table

def draw_game(game):
    table = create_table(game.headers(), game.body())
    game_container.innerHTML = ""
    game_container.appendChild(table)
    output.innerHTML = game.info()

def refresh():
    queryString.set("inputs", game.save())
    window.history.pushState(None, None, f"?{queryString}")
    draw_game(game)

def press(key):
    if(key == "undo"):
        game.undo()
    elif(is_input(key)):
        game.input(parse_input(key))
    else:
        return
    refresh()

def handle_click(event):
    button = event.target.closest("[data-key]")
    if(button):
        press(button.dataset.key)

def handle_keydown(event):
    if(event.ctrlKey or event.metaKey or event.altKey):
        return
    if(event.key == "Backspace"):
        press("undo")
    elif(len(event.key) == 1):
        press(event.key)

draw_game(game)

add_event_listener(keypad, "click", handle_click)
add_event_listener(document, "keydown", handle_keydown)
