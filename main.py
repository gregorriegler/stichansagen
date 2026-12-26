from stichansagen import Stichansagen, rounds_for, is_input, parse_input
from cells import table_html
from js import window, document, location, URLSearchParams
from pyodide.ffi.wrappers import add_event_listener


output = document.getElementById("output")
game_container = document.getElementById("game")
keypad = document.getElementById("keypad")
new_game = document.getElementById("newGame")

queryString = URLSearchParams.new(location.search)
players = queryString.getAll("p")
game = Stichansagen(rounds=rounds_for(queryString.get("mode")), players=players)
if(queryString.get("inputs")):
    game.load(queryString.get("inputs"))

def draw_game(game):
    game_container.innerHTML = table_html(game)
    output.textContent = game.info()
    new_game.hidden = not game.is_over()
    draw_keypad(game)

def draw_keypad(game):
    undo = keypad.querySelector("[data-key=undo]")
    keys = 1
    for button in keypad.querySelectorAll("button"):
        key = button.dataset.key
        if(is_input(key)):
            button.hidden = not game.allows(parse_input(key))
            if(not button.hidden):
                keys += 1
    one_row = keys <= 4
    columns = keys if one_row else (keys + 1) // 2
    keypad.style.setProperty("--columns", str(columns))
    keypad.classList.toggle("one-row", one_row)
    undo.style.gridColumn = "span 2" if (not one_row and keys % 2 == 1) else ""

def refresh():
    queryString.set("inputs", game.save())
    window.saveUrlSoon(f"?{queryString}")
    draw_game(game)

def start_new_game():
    query = URLSearchParams.new()
    for player in game.next_game_players():
        query.append("p", player)
    if(queryString.get("mode")):
        query.set("mode", queryString.get("mode"))
    window.startNewGame(f"?{query}")

def handle_new_game(_):
    if(game.is_over()):
        start_new_game()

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
add_event_listener(new_game, "click", handle_new_game)
add_event_listener(document, "keydown", handle_keydown)
