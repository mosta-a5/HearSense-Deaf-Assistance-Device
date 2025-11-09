
# HearSense: Deaf Assistance Device

HearSense is a Raspberry Pi-based device designed to assist individuals who are deaf or hard of hearing. It provides two core functionalities:

1. **Speech Transcription**: Converts spoken words into readable text using speech recognition and displays them on an OLED screen.
2. **Sound Direction Detection**: Uses two sound sensors to detect the direction of incoming sound, helping users identify where the sound is coming from.

---

## 🛠 Hardware Components
- Raspberry Pi (any model with GPIO and I2C support)
- 2 Digital Sound Sensors
- SSD1306 OLED Display (I2C interface)
- Microphone (USB or analog with sound card)
- Jumper wires
- Breadboard

---

## 🔌 Wiring
| Component         | Raspberry Pi GPIO Pin |
|------------------|------------------------|
| Sound Sensor 1    | GPIO14 (BCM 14)        |
| Sound Sensor 2    | GPIO4  (BCM 4)         |
| OLED SDA          | GPIO2 (BCM 2)          |
| OLED SCL          | GPIO3 (BCM 3)          |

---

## 💡 Features
- Real-time speech-to-text transcription
- OLED display for visual output
- Sound direction detection (Left/Right)
- Modular Python scripts for testing and integration

---

## 🧠 How It Works
- **Speech Recognition**: Records audio using PyAudio, processes it with Google Speech Recognition, and displays the result on the OLED.
- **Sound Direction**: Continuously monitors two sound sensors. When a sound is detected, it identifies which sensor picked it up first to infer direction.

---

## 🐍 Python Dependencies
Install the following Python libraries:
```bash
pip install speechrecognition pyaudio luma.oled RPi.GPIO
```

---

## 📁 File Overview
- `1_record_audio.py`: Records audio from microphone
- `2_transcribe_audio.py`: Converts audio to text
- `3_display_text.py`: Displays text on OLED
- `4_showing_recognized_audio_on_display.py`: Integrates transcription and display
- `5_sound_direction.py`: Detects sound direction using sensors

---

## 📜 License
This project is licensed under the **Creative Commons Attribution 4.0 International (CC BY 4.0)**.

You are free to:
- Share — copy and redistribute the material in any medium or format
- Adapt — remix, transform, and build upon the material for any purpose, even commercially

Under the following terms:
- **Attribution** — You must give appropriate credit to **Mostafa Alakhreety**, provide a link to the license, and indicate if changes were made.

License details: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

---

## 🙌 Credits
Created by **Mostafa Alakhreety**
