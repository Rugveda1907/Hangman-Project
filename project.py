# Hangman Game with ASCII Art
import random  # Import the random module to randomly select a word from the list

# ASCII art for hangman stages, each index represents a stage after a wrong guess
HANGMANPICS = ['''
  +---+
      |
      |
      |
     ===''', '''
  +---+
  O   |
      |
      |
     ===''', '''
  +---+
  O   |
  |   |
      |
     ===''', '''
  +---+
  O   |
 /|   |
      |
     ===''', '''
  +---+
  O   |
 /|\  |
      |
     ===''', '''
  +---+
  O   |
 /|\  |
 /    |
     ===''', '''
  +---+
  O   |
 /|\  |
 / \  |
     ===''']

# List of possible words to guess
someWords = '''apple banana mango strawberry 
orange grape pineapple apricot lemon coconut watermelon 
cherry papaya berry peach lychee muskmelon'''

# Convert the long string into a list of words by splitting at spaces
someWords = someWords.split(' ')

# Choose one word at random from the list
word = random.choice(someWords)

# Only run the following code if this script is executed directly
if __name__ == '__main__':
    print('Guess the word! HINT: word is a name of a fruit')  # Show hint to the player
    
    guessed_letters = []   # List to keep track of all guessed letters
    correct_letters = []   # List to keep only correct guessed letters
    wrong_guesses = 0      # Counter for wrong guesses
    max_wrong = len(HANGMANPICS) - 1  # Maximum number of wrong guesses allowed
    
    # Main game loop
    while True:
        print(HANGMANPICS[wrong_guesses])  # Print the current hangman stage
        
        # Show the word progress: display guessed letters or underscores for missing ones
        display_word = ''.join([letter if letter in correct_letters else '_' for letter in word])
        print('Word:', ' '.join(display_word))  # Print the word with spaces between characters
        
        # Print guessed letters so far
        print('Guessed letters:', ' '.join(guessed_letters))
        
        # Print how many lives are left
        print(f"Lives left: {max_wrong - wrong_guesses}")
        
        # Check if the word has been completely guessed
        if '_' not in display_word:
            print("\nCongratulations! You guessed the word:", word)  # Win message
            break  # Exit the game loop
        
        # Ask the player to input a guess
        guess = input('Enter a letter: ').lower()  # Convert input to lowercase
        
        # Validate input
        if not guess.isalpha() or len(guess) != 1:  # Input must be a single alphabet letter
            print("Please enter a single letter.")
            continue  # Skip back to the start of the loop
        
        if guess in guessed_letters:  # Prevent repeating guesses
            print("You already guessed that letter.")
            continue  # Skip back to the start of the loop
        
        # Add the guess to the list of guessed letters
        guessed_letters.append(guess)
        
        # If the guessed letter is in the word
        if guess in word:
            correct_letters.append(guess)  # Add it to the list of correct guesses
            print("Good guess!")  # Feedback
        else:
            wrong_guesses += 1  # Increase wrong guess count
            print("Wrong guess!")  # Feedback
            
            # Check if player has run out of lives
            if wrong_guesses == max_wrong:
                print(HANGMANPICS[wrong_guesses])  # Show final hangman
                print("\nYou lost! The word was:", word)  # Reveal the correct word
                break  # Exit the loop
