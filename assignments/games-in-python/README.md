# 📘 Assignment: Games in Python

## 🎯 Objective

Build a Hangman game using Python strings, loops, random selection, conditionals, and user input.

## 📝 Tasks

### 🛠️ Set Up the Game

#### Description
Choose a secret word and initialize the variables that track the player's progress.

#### Requirements
Completed program should:

- Randomly select a secret word from a predefined list
- Initialize a collection for guessed letters
- Track incorrect guesses separately from remaining guesses
- Set a maximum number of incorrect guesses

### 🛠️ Implement the Guessing Loop

#### Description
Repeatedly accept letter guesses and update the game's progress until the game ends.

#### Requirements
Completed program should:

- Prompt the player to enter one letter per guess
- Display the secret word as underscores for unguessed letters
- Reveal correctly guessed letters in their matching positions
- Track and display the number of incorrect guesses remaining
- Ignore or re-prompt for guesses that are not valid letters

### 🛠️ Complete the Game

#### Description
Finish the game with clear win and lose messages and prevent further guesses after it ends.

#### Requirements
Completed program should:

- End when every letter in the secret word has been guessed
- End when the player reaches the maximum number of incorrect guesses
- Display a win message and the secret word when the player wins
- Display a lose message and the secret word when the player loses
