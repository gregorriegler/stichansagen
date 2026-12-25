from stichansagen import Stichansagen, rounds_for, start_index
from cells import cell_html, total_html
from js import window, document, location, URLSearchParams
from pyodide.ffi.wrappers import add_event_listener


input_field = document.getElementById("inputs")
output = document.getElementById("output")
game_container = document.getElementById("game")

queryString = URLSearchParams.new(location.search)
players = queryString.getAll("p")
game = Stichansagen(rounds=rounds_for(queryString.get("mode")), players=players, start=start_index(queryString.get("start")))
if(queryString.get("inputs")):
    game.load(queryString.get("inputs"))
    input_field.value = game.save()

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

def handle_keypress(_):
    game.reset()
    game.load(input_field.value)
    input_field.value = game.save()
    queryString.set("inputs", game.save())
    window.history.pushState(None, None, f"?{queryString}")
    draw_game(game)

draw_game(game)

add_event_listener(input_field, "input", handle_keypress)

