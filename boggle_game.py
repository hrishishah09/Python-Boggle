import random
from tkinter import *
from tkinter import messagebox

def generate_letters():
    '''() -> list

    Returns 16 randomly chosen unique uppercase letters.
    Uses random module to chose these letters. 

    >>> generate_letters()
    ["A", "B", "C", "D",
    "E", "F", "G", "H",
    "I", "J", "K", "L",
    "M", "N", "O", "P"]
    '''

    letters = []
    possible_letters = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    num_of_letters = 0

    while num_of_letters < 16:
        index = random.randint(0,(len(possible_letters) - 1))
        letters.append(possible_letters[index])
        # Picks a random letter from the possible letters and adds it to the grid
        possible_letters = possible_letters[:index] + possible_letters[(index + 1):]
        # Removes the letter that just got added so all the letters in the grid are unique
        num_of_letters += 1
    return letters

def generate_positions():
    '''() -> list

    Returns a list that has the coordinates that correspond to the letters and their position in a grid.

    >>> generate_positions()
    ["00", "10", "20", "30",
     "01", "11", "21", "31",
     "02", "12", "22", "32",
     "03", "13", "23", "33"]
    '''

    positions = []
    # Loops through the rows(y) and the columns(x) to give each letter a coordinate
    for y in range(0,4):
        for x in range(0,4):
            positions.append(f"{x}{y}") # Assigns the coordinates in the form "xy"
    return positions

def check_letter(prev_letter, letter, letters, positions, previous_letters, current_length):
    '''(str, str, list, list, list, int) -> bool

    Returns True if the chosen letter neighbours the previous letter(horizontally, vertically or diagonally) and has not been already used.
    Returns False otherwise. 
    Raises ValueError if letter is not in letters.
    Raises IndexError if positions and letters lists do not align. 
    
    >>> check_letter("A", "B", ["A","B"], ["00","01"], ["A"], 1)
    True
    '''

    # If the letter is the first in the word then it can always be selected
    if current_length == 0:
        return True
    
    # calculating how many rows and columns away the next selected letter is
    x_distance = distance(unpack_coordinate(positions,letters,letter,"x"), unpack_coordinate(positions,letters,prev_letter,"x"))
    y_distance = distance(unpack_coordinate(positions,letters,letter,"y"), unpack_coordinate(positions,letters,prev_letter,"y"))

    # returns if the new letter is neighbouring the previous letter
    return x_distance <= 1 and y_distance <= 1 and not(x_distance == 0 and y_distance == 0) and letter not in previous_letters

def distance(a,b):
    '''(int, int) -> int

    Returns the absolute value of the difference of two integers.

    >>> distance(7, 3)
    4
    '''

    return abs(a - b)

def unpack_coordinate(positions,letters,letter,axis):
    '''(list, list, str, str) -> int

    Returns either the x or the y coordinate of a letter based on the position in the grid.
    Raises ValueError if letter is not in letters.
    Raises IndexError if positions and letters lists do not align. 

    >>> unpack_coordinate(["00"], ["A"], "A", "x")
    0
    '''

    coordinate = positions[letters.index(letter)]
    if axis == "x":
        return int(coordinate[0])
    return int(coordinate[1])

def update_labels():
    '''() -> None

    Updates the word display label to show the current word that is created by the letters that are selected.

    >>> update_labels()
    '''

    update = ""
    # Combining all of the entered letters into one string
    for letter in entered_letters:
        update += letter
    current_word_label["text"] = update # Updates the GUI labels

def enter_click(words_entered):
    '''(list) -> None

    Adds the current word to the words list if it is unique and then clears the selection box and the board.

    >>> enter_click(["HI", "HELLO"])
    '''

    global current_length
    global prev_letters
    global entered_letters

    # Combines all of the entered letters into one string
    current_word = ""
    for letter in entered_letters:
        current_word += letter

    # Adds the current word to the list if it isn't blank and not already entered
    if current_word != "" and current_word not in words_entered:
        words_entered.append(current_word)

    # Resets all of the variables for the next word
    current_length = 0
    prev_letters = []
    entered_letters = []
    
    update_labels() # Clears the word display box

    # Resets all of the button colours
    for button in buttons:
        button["bg"] = "lightgrey"
    
def letter_click(letter, letters, positions, button):
    '''(str, list, list, Button) -> None

    Adds the clicked letter to the current word if it is a valid letter and changes the corresponding button's colour. 

    >>> letter_click("A", ["A"], ["00"], Button)
    '''

    global current_length
    global prev_letters
    global entered_letters

    # Doesn't do anything if the letter has already been clicked
    if letter in entered_letters:
        return
    
    # Checks if it is the first letter or neighbouring the previous letter
    if len(prev_letters) == 0 or check_letter(prev_letters[-1], letter, letters, positions, prev_letters, current_length):
        current_length += 1
        prev_letters.append(letter)
        entered_letters.append(letter)
        button["bg"] = "red"

    update_labels() # updates the word display box
            
def endgame(words_entered, words):
    '''(list, list) -> None
    
    Calculates and shows the total score and score breakdown in a message box.
    Catches exceptions if the word lists do not exist or are invalid.

    >>> endgame([], [])
    '''

    try: 
        total_score = 0
        breakdown = ""

        # Loops through all of the entered words and counts the score
        for word in words_entered:
            if word in words:
                score = score_word(word)
                total_score += score
                breakdown += f"{word}: {score}\n"

        # Checks if there were any valid words entered
        if breakdown == "":
            breakdown = "No Valid Words Entered"

        # Shows the results in a message box
        messagebox.showinfo("Game Over", f"Total Score: {total_score}\n\nScore Breakdown:\n{breakdown}") 
        play_again_button.grid(row=7, column=0, columnspan=4, pady=10)

    except:
        # Just in case one of the lists aren't there
        print("Error with words list")

def score_word(word):
    '''(str) -> int

    Returns the score for a word based on the length of the word.

    >>> score_word("HI")
    1
    '''

    length = len(word)
    if length == 2:
        return 1
    elif length == 3:
        return 2
    elif length == 4:
        return 5
    elif length == 5:
        return 7
    elif length >= 6:
        return 10
    return 0

def reset_variables():
    '''() -> None
    
    Resets all of the variables and lists that the game uses to their starting state.

    >>> reset_variables()
    '''
    global letters
    global positions
    global prev_letters
    global entered_letters
    global current_length
    global words_entered

    letters = generate_letters() # Creates a new grid of letters
    positions = generate_positions() # Creates corresponding coordinates

    # Emptys and resets all other needed lists and variables
    prev_letters = []
    entered_letters = []
    current_length = 0
    words_entered = []

def reset_game():
    '''() -> None
    
    Resets the whole game board so the user can play again with a new grid of letters.

    >>> reset_game()
    '''
    reset_variables() # Reset everything

    # Updates the buttons and resets them
    for j in range(16):
        buttons[j]["text"] = letters[j]
        buttons[j]["bg"] = "lightgrey"

    current_word_label["text"] = "" # Clears the word display box
    play_again_button.grid_remove() # Hides the play again option

words = []
try:
    f = open("words.txt")
    for line in f:
        line = line.strip().upper()
        if line.isalpha():
            words.append(line)
    f.close()
except:
    print("Not found")

# Create all the needed variables
reset_variables()
buttons = []

# Create the Tkinter GUI window
window = Tk()
window.title("Boggle")

# Create current word display box
current_word_label = Label(window, text="", font=("Arial", 16))
current_word_label.grid(row=4, column=0, columnspan=4, pady=10)

# Create buttons for each letter
for i in range(16):
    button = Button(window, text = letters[i], width = 6, height = 3, bg = "lightgrey", font = ("Arial", 14))
    buttons.append(button)

# Place each button in a 4x4 grid
for y in range(4):
    for x in range(4):
        button_id = y * 4 + x
        buttons[button_id].grid(row = y, column = x, padx = 2, pady = 2)
        # Each button calls letter_click() when it is clicked
        buttons[button_id]["command"] = lambda button = buttons[button_id] : letter_click(button["text"], letters, positions, button)

# Create the enter word button
enter_button = Button(window, text = "Enter Word", width = 25, height = 2 ,font = ("Arial", 14), command = lambda : enter_click(words_entered))
enter_button.grid(row = 5, column = 0, columnspan= 4 , pady = 10)

# Create the end game button
end_button = Button(window, text = "End Game", width = 25, height = 2, font = ("Arial", 14), command = lambda : endgame(words_entered, words))
end_button.grid(row = 6, column = 0, columnspan = 4, pady = 10)

# Create play again button but hide it at the start
play_again_button = Button(window, text = "Play Again", width = 25, height = 2, font = ("Arial", 14), command = reset_game)
play_again_button.grid(row = 7, column = 0, columnspan = 4, pady = 10)
play_again_button.grid_remove()

if __name__ == "__main__":
    window.mainloop()