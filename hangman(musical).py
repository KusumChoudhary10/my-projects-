import random 
import string
from songs import songs

def get_valid_song():
    song = random.choice(songs)
    # Ensure the song does not contain hyphens or spaces
    while '-' in song or ' ' in song:
        song = random.choice(songs)

    return song.upper()

def sangeet():
    song = get_valid_song()
    song_letters = set(song)                      # letters in the song 
    alphabet = set(string.ascii_uppercase)
    used_letters = set()                          # what the user has guessed

    # Getting user input
    while len(song_letters) > 0:
        # Letters used
        print("You have guessed these letters: ", " ".join(used_letters))

        # Display current progress
        song_list = [letter if letter in used_letters else '-' for letter in song]
        print("Current song: ", " ".join(song_list))

        # Get user input
        user_letter = input("Guess a letter: ").upper()
        if user_letter in alphabet - used_letters:
            used_letters.add(user_letter)
            if user_letter in song_letters:
                song_letters.remove(user_letter)

        elif user_letter in used_letters:
            print("You have already used that character. Please try again.")
        else:
            print("Invalid character. Please try again.") 

    print(f"Congratulations! You guessed the song: {song}")


sangeet()