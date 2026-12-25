from cells import cell_html, table_html
from stichansagen import Stichansagen


def test_empty_cell():
    assert cell_html("") == ""

def test_called_cell():
    assert cell_html("2") == '<div class="cell"><span class="tricks">2</span></div>'

def test_cell_of_player_who_has_to_call():
    assert cell_html("?") == '<div class="cell"><span class="tricks"><span class="dran">█</span></span></div>'

def test_cell_of_player_who_has_to_enter_tricks():
    assert cell_html("1/?") == '<div class="cell"><span class="tricks">1 / <span class="dran">█</span></span></div>'

def test_correct_cell():
    assert cell_html("2/2:7") == '<div class="cell"><span class="tricks">2 / 2</span><span class="points correct">7</span></div>'

def test_wrong_cell():
    assert cell_html("2/3:-7") == '<div class="cell"><span class="tricks">2 / 3</span><span class="points wrong">-7</span></div>'

def game(inputs=[], rounds=[1, 2, "K"], players=["Max", "Tina"]):
    game = Stichansagen(rounds=rounds, players=list(players))
    game.load(inputs)
    return game

def test_table_has_a_column_per_player():
    assert '<thead><tr><th></th><th>Max</th><th>Tina</th></tr></thead>' in table_html(game())

def test_table_escapes_player_names():
    assert '<th>&lt;b&gt;</th>' in table_html(game(players=["<b>", "Tina"]))

def test_table_knows_its_number_of_rounds():
    assert table_html(game()).startswith('<table style="--rounds:3">')

def test_table_shows_all_rounds_from_the_start():
    html = table_html(game())
    assert '<tr class="current"><td>1</td><td></td><td>' + cell_html("?") + '</td></tr>' in html
    assert '<tr class="future"><td>2</td><td></td><td></td></tr>' in html
    assert '<tr class="future"><td>K</td><td></td><td></td></tr>' in html

def test_table_marks_played_and_current_round():
    html = table_html(game([0, 1, 0, 1]))
    assert '<tr class="played"><td>1</td><td>' + cell_html("1/1:6") + '</td><td>' + cell_html("0/0:5") + '</td></tr>' in html
    assert '<tr class="current"><td>2</td>' in html

def test_table_has_no_current_round_when_over():
    html = table_html(game([0, 1, 0, 1], rounds=[1]))
    assert 'current' not in html
    assert '<tr class="played"><td>1</td>' in html

def test_table_shows_totals_and_marks_the_leader():
    html = table_html(game([0, 1, 0, 1]))
    assert '<tfoot><tr><td>Σ</td><td class="lead">6</td><td>5</td></tr></tfoot>' in html

def test_table_marks_nobody_when_all_are_equal():
    assert '<tfoot><tr><td>Σ</td><td>0</td><td>0</td></tr></tfoot>' in table_html(game())
