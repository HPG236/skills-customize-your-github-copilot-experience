
# 📘 Assignment: Hangman

## 🎯 Objective

Build a command-line Hangman game in Python that lets a player guess letters to reveal a hidden word before running out of attempts. Focus on string manipulation, control flow, and user input handling.

## 📝 Tasks

### 🛠️	Implement Hangman Game

#### Description
Create a playable terminal Hangman game that selects a random word, accepts single-letter guesses, shows progress, and ends with a win or loss message.

#### Requirements
Completed program should:

- Randomly choose a word from a predefined list
- Display current word progress as underscores separated by spaces (e.g., _ a _ _ m a n)
- Accept single-letter input (case-insensitive) and ignore repeated guesses
- Track and display remaining incorrect attempts
- End the game when the word is guessed or attempts are exhausted; reveal the word on loss

#### Example
```
Word: _ _ _ _ _ _
Guesses left: 6
Enter a letter: a
Word: _ a _ _ _ _
Guesses left: 6
Enter a letter: z
Incorrect! Guesses left: 5
...
You win! The word was: 'python'
```

### 🛠️	Optional: Enhancements

#### Description
Add optional features to improve gameplay or code quality.

#### Requirements

- Add ASCII-art hangman progress
- Support difficulty levels (e.g., word length or attempts)
- Load words from an external file

