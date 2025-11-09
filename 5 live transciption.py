import time  # Import the time module for adding delays
import speech_recognition as sr  # Import the speech_recognition library for speech recognition
from luma.core.interface.serial import i2c  # Import the I2C interface from luma library
from luma.oled.device import ssd1306  # Import the SSD1306 OLED device from luma library
from luma.core.render import canvas  # Import the canvas for rendering graphics on the OLED display
import pyaudio  # Import the PyAudio library for audio recording
import wave  # Import the wave module for working with WAV audio files

# Function to record audio
def record_audio(output_filename, duration=12, sample_rate=44100, chunk_size=1024, channels=2, format=pyaudio.paInt16):
    # Initialize PyAudio
    audio = pyaudio.PyAudio()

    # Open stream
    stream = audio.open(format=format,
                        channels=channels,
                        rate=sample_rate,
                        input=True,
                        frames_per_buffer=chunk_size)

    print("Recording...")

    frames = []

    # Record audio for the specified duration
    for i in range(0, int(sample_rate / chunk_size * duration)):
        data = stream.read(chunk_size)
        frames.append(data)

    print("Finished recording.")

    # Stop and close the stream
    stream.stop_stream()
    stream.close()
    audio.terminate()

    # Save the recorded audio to a WAV file
    with wave.open(output_filename, 'wb') as wf:
        wf.setnchannels(channels)
        wf.setsampwidth(audio.get_sample_size(format))
        wf.setframerate(sample_rate)
        wf.writeframes(b''.join(frames))

# Function to recognize speech from an audio file
def recognize_speech(audio_file_path):
    r = sr.Recognizer()
    with sr.AudioFile(audio_file_path) as source:
        audio = r.record(source)  # Read the entire audio file
    try:
        words = r.recognize_google(audio)  # Recognize speech using Google's service
        return words  # Return the recognized words
    except sr.UnknownValueError:
        return "Voice is unclear"  # If speech is unclear, return this message
    except sr.RequestError as e:
        return f"Could not request results from Google Speech Recognition service; {e}"  # If there's an error with the service, return this message

# Function to display text on the OLED display
def display_text_on_oled(words):
    # Define the I2C serial interface
    serial = i2c(port=1, address=0x3C)

    # Initialize the OLED display
    device = ssd1306(serial)

    # Display text on the OLED display
    with canvas(device) as draw:
        draw.text((0, 20), words , fill="white")  # Display text on the OLED display at position (0, 20) in white color

    # Add a delay to keep the text visible for 8 seconds
    time.sleep(8)

# Main function
def main():
    output_filename = "recorded_audio.wav"  # Output filename for the recorded audio
    duration = 5  # Duration of audio recording in seconds
    record_audio(output_filename, duration)  # Record audio and save it to the output filename
    print("Audio recorded and saved as:", output_filename)  # Print the filename of the recorded audio

    audio_file_path = output_filename  # Set the audio file path for speech recognition
    words = recognize_speech(audio_file_path)  # Recognize speech from the audio file
    print("Recognized words:", words)  # Print the recognized words
    display_text_on_oled(words)  # Display the recognized words on the OLED display

# Execute the main function if this script is run directly
if __name__ == "__main__":
    main()
