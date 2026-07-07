import random  

hangman_pic = [
    r"""
    ---------
            |
            |
            |
        ____|____,
    """,
    r"""
    ---------
        o   |
            |
            |
        ____|____,
    """,
    r"""
    ----------
        o    |
        |    |
             |
         ____|____,
    """,
    r"""
    ----------
        o    |
       /|    |
             |
         ____|____,
    """,
    r"""
    ----------
        o    |
       /|\   |
             |
         ____|____,
    """,
    r"""
    ----------
        o    |
       /|\   |
       /     |
         ____|____,
    """,
    r"""
    ----------
        o    |
       /|\   |
       / \   |
         ____|____,
    """
]

word_list = ["Hannibal", "interstellar", "rockstar", "tamasha", "october", "Orphan"]

def Play_game():
   
    secret_word = random.choice(word_list).lower()
    guessed = set()
    wrong = 0
    max_wrong = len(hangman_pic) - 1
    
    print("Welcome to Hangman Game") 
    
    while True:
        print(hangman_pic[wrong])
        
        display_word = ""
        for char in secret_word:
            if char in guessed:
                display_word += char + " "
            else:
                display_word += "_ "
        print(display_word)
        if set(secret_word).issubset(guessed):
            print(f"You Won Baby! The word was: {secret_word}")
            break
        if wrong == max_wrong:
            print(f"Game Over! You ran out of tries. The word was: {secret_word}")
            break
        guess = input("Guess a letter: ").lower()
        if len(guess) != 1 or not guess.isalpha():
            print("Please enter a single letter")
            continue
        if guess in guessed:
            print("You already guessed that letter")
            continue
        guessed.add(guess)
        if guess not in secret_word:
            wrong += 1
Play_game()