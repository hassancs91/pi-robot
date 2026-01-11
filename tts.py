# ===========================================
# TTS.PY - Text to Speech
# ===========================================
# This script takes text and makes the
# computer speak it out loud using OpenAI!
# ===========================================

# Step 1: Import the tools we need
from openai import OpenAI   # Talks to OpenAI
from dotenv import load_dotenv  # Loads our secret API key
import pygame               # Plays audio files
import time

# Step 2: Load our secret API key from .env file
load_dotenv()

# Step 3: Create a connection to OpenAI
client = OpenAI()

# Step 4: Settings
VOICE = "alloy"  # Robot voice (friendly and neutral)
FILENAME = "robot_voice.mp3"  # Where to save the speech


def speak(text):
    """
    This function takes text and speaks it!
    1. Sends text to OpenAI
    2. Gets back audio
    3. Plays the audio
    """
    print("=" * 40)
    print("ROBOT SAYS:", text)
    print("=" * 40)

    print("\nGenerating speech...")

    # Send text to OpenAI TTS (Text-to-Speech)
    response = client.audio.speech.create(
        model="tts-1",      # The TTS model
        voice=VOICE,        # Which voice to use
        input=text          # What to say
    )

    # Save the audio to a file
    response.stream_to_file(FILENAME)
    print("Saved to:", FILENAME)

    # Play the audio!
    print("Playing audio...\n")
    play_audio(FILENAME)


def play_audio(filename):
    """
    This function plays an audio file.
    Uses pygame to play MP3 files.
    """
    # Start pygame mixer (audio player)
    pygame.mixer.init()

    # Load the audio file
    pygame.mixer.music.load(filename)

    # Play it!
    pygame.mixer.music.play()

    # Wait until it's done playing
    while pygame.mixer.music.get_busy():
        time.sleep(0.1)

    # Clean up
    pygame.mixer.quit()


# ===========================================
# MAIN PROGRAM - This runs when you start!
# ===========================================
if __name__ == "__main__":
    print("\n*** TEXT TO SPEECH ***\n")

    # What should the robot say?
    message = "Hello! I am your robot friend. Nice to meet you!"

    # Make the robot speak!
    speak(message)

    print("\nDone!")
