# Import the speech_recognition library
import speech_recognition as sr

# Create a Recognizer object
r = sr.Recognizer()

# Specify the path to the WAV audio file
audio_file_path = "/home/dpg/Desktop/recorded_audio.wav"

# Open the audio file and read its contents
with sr.AudioFile(audio_file_path) as source:
    # Record the entire audio from the source
    audio = r.record(source)

try:
    # Attempt to transcribe the speech using Google Web Speech API
    words = r.recognize_google(audio)
    # Print the recognized words
    print("Recognized words:", words)
except sr.UnknownValueError:
    # Handle case where speech cannot be understood
    print("Could not understand audio")
except sr.RequestError as e:
    # Handle error fetching results from Google Web Speech API
    print(f"Error fetching results from Google Web Speech API: {e}")
