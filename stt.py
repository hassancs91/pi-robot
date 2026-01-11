# ===========================================
# STT.PY - Speech to Text
# ===========================================
# This script listens to your voice and
# converts it to text using OpenAI Whisper!
# ===========================================

# Step 1: Import the tools we need
import sounddevice as sd    # Records audio from microphone
from scipy.io.wavfile import write  # Saves audio to a file
from openai import OpenAI   # Talks to OpenAI
from dotenv import load_dotenv  # Loads our secret API key
import os

# Step 2: Load our secret API key from .env file
load_dotenv()

# Step 3: Create a connection to OpenAI
client = OpenAI()

# Step 4: Settings for recording
DURATION = 5        # How many seconds to record
SAMPLE_RATE = 44100 # Audio quality (44100 is CD quality!)
FILENAME = "my_voice.wav"  # Where to save the recording


def record_audio():
    """
    This function records your voice!
    It listens for 5 seconds and saves to a file.
    """
    print("=" * 40)
    print("GET READY TO SPEAK!")
    print("Recording for", DURATION, "seconds...")
    print("=" * 40)

    # Record audio from microphone
    audio = sd.rec(
        int(DURATION * SAMPLE_RATE),  # How many samples to record
        samplerate=SAMPLE_RATE,        # Audio quality
        channels=1,                    # 1 = mono (one microphone)
        dtype='int16'                  # Audio format
    )

    # Wait until recording is done
    sd.wait()

    print("Done recording!")

    # Save the audio to a file
    write(FILENAME, SAMPLE_RATE, audio)
    print("Saved to:", FILENAME)

    return FILENAME


def transcribe_audio(filename):
    """
    This function sends audio to OpenAI Whisper
    and gets back the text of what you said!
    """
    print("\nSending to OpenAI Whisper...")

    # Open the audio file
    with open(filename, "rb") as audio_file:
        # Send to OpenAI and get text back
        response = client.audio.transcriptions.create(
            model="whisper-1",      # The Whisper model
            file=audio_file         # Our audio file
        )

    # Return the text
    return response.text


# ===========================================
# MAIN PROGRAM - This runs when you start!
# ===========================================
if __name__ == "__main__":
    print("\n*** SPEECH TO TEXT ***\n")

    # Step A: Record your voice
    audio_file = record_audio()

    # Step B: Convert to text
    text = transcribe_audio(audio_file)

    # Step C: Show what you said!
    print("\n" + "=" * 40)
    print("YOU SAID:")
    print(text)
    print("=" * 40)
