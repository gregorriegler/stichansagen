from stichansagen import Stichansagen
from stichansagen import Play
from stichansagen import rounds_for
from stichansagen import start_index
from textwrap import dedent


def test_starts_empty():
    game = Stichansagen()
    assert game.players == []
    assert game.headers() == [""]
    assert game.body() == [['1'],['']]
    assert game.is_over() == False

def test_add_player():
    game = Stichansagen()
    game.add_player("Gregor")
    assert game.players == ["Gregor"]
    assert game.headers() == ["", "Gregor"]

def test_add_another_player():
    game = Stichansagen()
    game.add_player("Gregor")
    game.add_player("Christina")
    assert game.players == ["Gregor", "Christina"]
    assert game.headers() == ["", "Gregor", "Christina"]

def test_starts_with_players():
    game = Stichansagen(players=["Gregor", "Christina"])
    assert game.players == ["Gregor", "Christina"]
    
def test_body():
    game = Stichansagen()
    game.add_player("Gregor")
    game.add_player("Christina")
    assert game.body() == [
        ["1", "", "?"],
        ["", "0", "0"]
    ]
    assert game.gibt() == "Gregor"

def test_call_1():
    game = Stichansagen()
    game.add_player("Gregor")
    game.add_player("Christina")
    
    game.input(1)

    assert game.body() == [
        ["1", "?", "1"],
        ["", "0", "0"]
    ]

def test_call_2():
    game = Stichansagen()
    game.add_player("Gregor")
    game.add_player("Christina")
    
    game.input(1)
    game.input(0)
    
    assert game.body() == [
        ["1", "0", "1/?"],
        ["", "0", "0"]
    ]

def test_correct_6():
    game = Stichansagen()
    game.add_player("Gregor")
    game.add_player("Christina")
   
    game.input(1)
    game.input(0)
    game.input(1)
    
    assert game.body() == [
        ["1", "0/?", "1/1:6"],
        ["", "0", "6"]
    ]

def test_start_next_round():
    game = Stichansagen()
    game.add_player("Gregor")
    game.add_player("Christina")
    
    game.input(0)
    game.input(1)
    game.input(2)
    game.input(1)
    game.input(3)
    
    assert game.body() == [
        ["1", "1/1:6", "0/2:-5"],
        ["2", "3", "?"],
        ["", "6", "-5"]
    ]

def test_play_til_end():
    game = Stichansagen(rounds = [1])
    game.add_player("Gregor")
    game.add_player("Christina")
    
    game.input(1)
    game.input(0)
    assert game.is_over() == False
    game.input(1)
    assert game.is_over() == False
    assert game.info() == "Gregor gibt 1"
    game.input(0)
    assert game.is_over() == True
    assert game.info() == "Christina won"

    assert game.body() == [
        ["1", "0/0:5", "1/1:6"],
        ["", "5", "6"]
    ]

def test_reset():
    game = Stichansagen(rounds = [1, 1])
    game.add_player("Gregor")
    game.add_player("Christina")

    game.reset()

    assert game.body() == [
        ["1", "", "?"],
        ["", "0", "0"]
    ]

def test_undo():
    game = Stichansagen(rounds = [1, 2])
    game.add_player("Gregor")
    game.add_player("Christina")
    game.input(1)

    game.undo()
    
    assert game.body() == [
        ["1", "", "?"],
        ["", "0", "0"]
    ]

def test_undo2():
    game = Stichansagen(rounds = [1, 2])
    game.add_player("Gregor")
    game.add_player("Christina")
    game.input(1)
    game.input(1)

    game.undo()
    
    assert game.body() == [
        ["1", "?", "1"],
        ["", "0", "0"]
    ]

def test_ignore_too_many_inputs():
    game = Stichansagen(rounds = [1])
    game.add_player("Gregor")
    game.input(1)
    game.input(1)
    game.input(1)
    assert game.is_over() == True

    assert game.inputs == [1, 1]

def test_load_input_array():
    game = Stichansagen(rounds = [1])
    game.add_player("Gregor")
    game.add_player("Christina")
    
    game.load([1,0,1,0])
    
    assert game.body() == [
        ["1", "0/0:5", "1/1:6"],
        ["", "5", "6"]
    ]

def test_load_input_string():
    game = Stichansagen(rounds = [1])
    game.add_player("Gregor")
    game.add_player("Christina")
    
    game.load("101g0")
    
    assert game.body() == [
        ["1", "0/0:5", "1/1:6"],
        ["", "5", "6"]
    ]

def test_save():
    game = Stichansagen(rounds = [1])
    game.add_player("Gregor")
    game.add_player("Christina")
    game.load("1010")
    
    assert game.save() == "1010"


def test_play_print():
    assert(Play().print() == "")

def test_play_call_1():
    assert(Play().input(0).print() == "0")

def test_play_correct_5():
    assert(Play().input(0).input(0).print() == "0/0:5")

def test_play_wrong_5():
    assert(Play().input(0).input(3).print() == "0/3:-5")

def test_play_call_9():
    assert(Play().input(9).print() == "9")

def test_play_correct_14():
    assert(Play().input(9).input(9).print() == "9/9:14")

def test_play_wrong_14():
    assert(Play().input(9).input(1).print() == "9/1:-14")

def test_play_print_dran():
    assert(Play().print_dran() == "?")

def test_play_print_dran():
    assert(Play().input(1).print_dran() == "1/?")
def test_long_game_is_default():
    assert Stichansagen().rounds == rounds_for("long")
    assert rounds_for("long") == [1,2,3,4,5,6,7,8,9,10,9,8,7,6,5,4,3,2,1,"K"]

def test_short_game_plays_odd_up_and_even_down():
    assert rounds_for("short") == [1,3,5,7,9,10,8,6,4,2,"K"]

def test_unknown_mode_is_long():
    assert rounds_for(None) == rounds_for("long")
    assert rounds_for("foo") == rounds_for("long")

def test_short_game_is_over_after_its_rounds():
    game = Stichansagen(rounds=rounds_for("short"), players=["Gregor", "Christina"])
    game.load([0] * (11 * 2 * 2 - 1))
    assert game.is_over() == False
    assert game.info() == "Gregor gibt K"
    game.input(0)
    assert game.is_over() == True

def test_first_player_gives_first_by_default():
    game = Stichansagen(players=["A", "B", "C"])
    assert game.gibt() == "A"
    assert game.body()[0] == ["1", "", "?", ""]

def test_other_player_can_give_first():
    game = Stichansagen(players=["A", "B", "C"], start=1)
    assert game.gibt() == "B"
    assert game.body()[0] == ["1", "", "", "?"]

def test_last_player_gives_first_and_first_player_calls():
    game = Stichansagen(players=["A", "B", "C"], start=2)
    assert game.gibt() == "C"
    assert game.body()[0] == ["1", "?", "", ""]

def test_giving_moves_on_from_the_starting_player():
    game = Stichansagen(players=["A", "B", "C"], start=1)
    game.load([0, 0, 0, 0, 0, 1])
    assert game.gibt() == "C"
    assert game.body()[1] == ["2", "?", "", ""]

def test_start_survives_undo():
    game = Stichansagen(players=["A", "B", "C"], start=1)
    game.input(0)
    game.undo()
    assert game.body()[0] == ["1", "", "", "?"]

def test_start_index():
    assert start_index("2") == 2
    assert start_index(None) == 0
    assert start_index("foo") == 0
    assert start_index("-1") == 0
