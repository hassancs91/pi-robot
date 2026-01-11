# ===========================================
# CHAT.PY - Talk to Your Robot!
# ===========================================
# This script lets you have a conversation
# with your robot using your voice!
#
# How it works:
# 1. You speak -> Robot listens (STT)
# 2. Robot thinks -> ChatGPT responds
# 3. Robot speaks -> You hear the answer (TTS)
# ===========================================

# Step 1: Import the tools we need
import sounddevice as sd    # Records audio from microphone
from scipy.io.wavfile import write  # Saves audio to a file
from openai import OpenAI   # Talks to OpenAI
from dotenv import load_dotenv  # Loads our secret API key
import pygame               # Plays audio files
import time

# Step 2: Load our secret API key from .env file
load_dotenv()

# Step 3: Create a connection to OpenAI
client = OpenAI()

# Step 4: Settings
DURATION = 5        # How many seconds to record
SAMPLE_RATE = 44100 # Audio quality
VOICE = "alloy"     # Robot voice


# ===========================================
# STEP A: Listen to your voice (STT)
# ===========================================
def listen():
    """
    Records your voice and converts it to text.
    Returns: what you said (as text)
    """
    print("\n" + "=" * 40)
    print("LISTENING... Speak now!")
    print("(Recording for", DURATION, "seconds)")
    print("=" * 40)

    # Record audio
    audio = sd.rec(
        int(DURATION * SAMPLE_RATE),
        samplerate=SAMPLE_RATE,
        channels=1,
        dtype='int16'
    )
    sd.wait()

    # Save to file
    write("my_voice.wav", SAMPLE_RATE, audio)
    print("Done recording!")

    # Send to Whisper to get text
    print("Converting speech to text...")
    with open("my_voice.wav", "rb") as audio_file:
        response = client.audio.transcriptions.create(
            model="whisper-1",
            file=audio_file
        )

    text = response.text
    print("\nYOU SAID:", text)
    return text


# ===========================================
# STEP B: Ask ChatGPT for a response
# ===========================================
def think(user_message):
    """
    Sends your message to ChatGPT and gets a response.
    Returns: what the robot wants to say
    """
    print("\nRobot is thinking...")

    # Send to ChatGPT
    response = client.chat.completions.create(
        model="gpt-4o-mini",  # Fast and smart model
        messages=[
            {
                "role": "system",
                "content": "You are a friendly robot assistant. "
                           "Keep your answers short and fun! "
                           "You are talking to a child."
            },
            {
                "role": "user",
                "content": user_message
            }
        ]
    )

    # Get the robot's answer
    answer = response.choices[0].message.content
    print("ROBOT THINKS:", answer)
    return answer


# ===========================================
# STEP C: Make the robot speak (TTS)
# ===========================================
def speak(text):
    """
    Converts text to speech and plays it.
    """
    print("\nRobot is speaking...")

    # Convert text to speech
    response = client.audio.speech.create(
        model="tts-1",
        voice=VOICE,
        input=text
    )

    # Save to file
    response.stream_to_file("robot_voice.mp3")

    # Play the audio
    pygame.mixer.init()
    pygame.mixer.music.load("robot_voice.mp3")
    pygame.mixer.music.play()

    # Wait until done playing
    while pygame.mixer.music.get_busy():
        time.sleep(0.1)

    pygame.mixer.quit()


# ===========================================
# MAIN PROGRAM - The conversation loop!
# ===========================================
if __name__ == "__main__":
    print("\n" + "=" * 50)
    print("   WELCOME TO ROBOT CHAT!")
    print("   Talk to your robot friend!")
    print("   Say 'goodbye' to exit")
    print("=" * 50)

    # Keep chatting until user says goodbye
    while True:
        # Step 1: Listen to the user
        user_said = listen()

        # Check if user wants to quit
        if "goodbye" in user_said.lower() or "bye" in user_said.lower():
            speak("Goodbye my friend! See you next time!")
            print("\n*** CHAT ENDED ***")
            break

        # Step 2: Get ChatGPT's response
        robot_response = think(user_said)

        # Step 3: Speak the response
        speak(robot_response)

        print("\n" + "-" * 40)
        print("Say something else, or say 'goodbye' to exit!")
