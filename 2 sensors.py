import RPi.GPIO as GPIO
import time

# Define the GPIO pin connected to the digital sensor
S1 = 14
S2 = 4
# Set up GPIO using BCM numbering
GPIO.setmode(GPIO.BCM)

# Set up the sensor pin as input
GPIO.setup(S1, GPIO.IN)
GPIO.setup(S2, GPIO.IN)

try:
    while True:
        # Read the digital sensor signal
        sensor_state2 = GPIO.input(S2)
        sensor_state1 = GPIO.input(S1)
        # Check if the sensor signal is high
        if sensor_state1 == GPIO.HIGH:
            print("s1")
        if sensor_state2 == GPIO.HIGH:
            print("s2")
        # Wait for a short duration to avoid high CPU usage
        time.sleep(0.1)

except KeyboardInterrupt:
    # Clean up GPIO on keyboard interrupt
    GPIO.cleanup()
