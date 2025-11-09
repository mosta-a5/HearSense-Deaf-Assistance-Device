import time  # Import the time module for adding delays
import speech_recognition as sr  # Import the speech_recognition library for speech recognition
from luma.core.interface.serial import i2c  # Import the I2C interface from luma library
from luma.oled.device import ssd1306  # Import the SSD1306 OLED device from luma library
from luma.core.render import canvas  # Import the canvas for rendering graphics on the OLED display

# Function to perform speech recognition on an audio file
def recognize_speech(audio_file_path):
    r = sr.Recognizer()  # Initialize the recognizer
    with sr.AudioFile(audio_file_path) as source:
        audio = r.record(source)  # Read the entire audio file
    try:
        words = r.recognize_google(audio)  # Perform speech recognition using Google's service
        return words  # Return the recognized words
    except sr.UnknownValueError:
        return "Voice is unclear"  # If speech is unclear, return this message
    except sr.RequestError as e:
        return f"Could not request results from Google Speech Recognition service; {e}"  # If there's an error with the service, return this message

# Function to display text on the OLED display
def display_text_on_oled(words):
    serial = i2c(port=1, address=0x3C)  # Initialize the I2C serial interface
    device = ssd1306(serial)  # Initialize the OLED display
    with canvas(device) as draw:  # Use the canvas to draw on the OLED display
        draw.text((0, 20), words , fill="white")  # Display text on the OLED display at position (0, 20) in white color
    time.sleep(8)  # Add a delay to keep the text visible for 8 seconds

# Main function to orchestrate the speech recognition and OLED display
def main():
    audio_file_path = "/home/dpg/Desktop/recorded_audio.wav"  # Path to the audio file
    words = recognize_speech(audio_file_path)  # Perform speech recognition
    print("Recognized words:", words)  # Print the recognized words
    display_text_on_oled(words)  # Display the recognized words on the OLED display

# Execute the main function if this script is run directly
if __name__ == "__main__":
    main()
