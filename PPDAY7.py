
logo = (r""" _                                             
| |                                            
| |__   __ _ _ __   __ _ _ __ ___   __ _ _ __  
| '_ \ / _` | '_ \ / _` | '_ ` _ \ / _` | '_ \ 
| | | | (_| | | | | (_| | | | | | | (_| | | | |
|_| |_|\__,_|_| |_|\__, |_| |_| |_|\__,_|_| |_|
                    __/ |                      
                   |___/                       """)

print(logo)
stages = [r"""+---+

  |   |
  O   |
 /|\  |
 / \  |
      |
=========""", r""" +---+

  |   |
  O   |
 /|\  |
 /    |
      |
=========""", r"""+---+

  |   |
  O   |
 /|\  |
      |
      |
=========""", r"""+---+

  |   |
  O   |
 /|   |
      |
      |
=========""", r"""+---+

  |   |
  O   |

  |   |
      |
      |
=========
""", r"""+---+

  |   |
  O   |
      |
      |
      |
=========""", r"""+---+

  |   |
      |
      |
      |
      |
========="""]


import random

lives = 6

word_list = ["apple", "banana", "cherry", "scramble", "hangman", "python",  "developer", "spatula", "engine", "loud", "python", "enigma"]
chosen_word = random.choice(word_list)
#print(choosen_word)
print("you have 6 lives for each word.")

placeholder = ""
number_of_letters = len(chosen_word)
for position in range(number_of_letters):
    placeholder += "_"
print(placeholder)

game_over = False
correct_letters = [ ]


while not game_over :
    guess = input("guess a letter: ").lower()
    #print(guess)

    if guess in correct_letters :
        print(f"you have already guessed {guess}.")
    elif guess not in correct_letters:
        print()


    display = ""
    for letter in chosen_word :
        if letter == guess:
            display += letter
            correct_letters.append(guess)
        elif letter in correct_letters:
            display += letter
        else:
            display += "_"

    if guess not in chosen_word:
        lives -= 1
        print(f"{guess} is not in the chosen word.")
        if lives == 0 :
            game_over = True
            print("***YOU LOSE!***")
            print(f"the correct word is {chosen_word}.")

    print(display)
    if "_" not in display:
        game_over = True
        print("***YOU WIN***!")

    print(stages[lives])
















































#create an empty sring called place holder
#for each letter in the choosen word, add a "_" to placeholder
#if the choosen word was apple, placeholder should be _____ with 5 "_" representing each letter to guess
#create a display variable that puts the letter in the right postiton



#use a while loop to let the user guess again
#the loop should only stop once the user has guessed all the letters in the choosen word.
#when display have no more blanks, they have won

#create a variable called lives to keep track of the number of lives left. set lives to be 6
#if guess is not a letter in the choosen word, live should reduce by 1
# if life reains zero, then you loose!



