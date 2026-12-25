from cells import cell_html, total_html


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

def test_total():
    assert total_html("33") == '<div class="cell"><span class="points total">33</span></div>'
