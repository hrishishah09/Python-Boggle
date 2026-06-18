import boggle_game

letters = [
        "A", "B", "C", "D",
        "E", "F", "G", "H",
        "I", "J", "K", "L",
        "M", "N", "O", "P"
    ]
positions = boggle_game.generate_positions()

def test_generate_positions():
    expected = [
        "00", "10", "20", "30",
        "01", "11", "21", "31",
        "02", "12", "22", "32",
        "03", "13", "23", "33"
    ]
    print(positions, expected)

def test_distance():
    print(boggle_game.distance(5, 2), 3)
    print(boggle_game.distance(0, 0), 0)
    print(boggle_game.distance(1, 4), 3)

def test_unpack_coordinate():
    print(boggle_game.unpack_coordinate(positions, letters, "A", "x"), 0)
    print(boggle_game.unpack_coordinate(positions, letters, "A", "y"), 0)
    print(boggle_game.unpack_coordinate(positions, letters, "F", "x"), 1)
    print(boggle_game.unpack_coordinate(positions, letters, "F", "y"), 1)

def test_check_letter():
    print(boggle_game.check_letter("", "A", letters, positions, [], 0), True)
    print(boggle_game.check_letter("A", "B", letters, positions, ["A"], 1), True)
    print(boggle_game.check_letter("A", "E", letters, positions, ["A"], 1), True)
    print(boggle_game.check_letter("A", "F", letters, positions, ["A"], 1), True)
    print(boggle_game.check_letter("A", "P", letters, positions, ["A"], 1), False)
    print(boggle_game.check_letter("A", "A", letters, positions, ["A"], 1), False)

def test_score_word():
    print(boggle_game.score_word("AA"), 1)
    print(boggle_game.score_word("AAA"), 2)
    print(boggle_game.score_word("AAAA"), 5)
    print(boggle_game.score_word("AAAAA"), 7)
    print(boggle_game.score_word("AAAAAA"), 10)

def test_generate_letters():
    letters = boggle_game.generate_letters()
    print(len(letters), 16)

test_generate_positions()
test_distance()
test_unpack_coordinate()
test_check_letter()
test_score_word()
test_generate_letters()