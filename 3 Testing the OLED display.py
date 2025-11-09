from luma.core.interface.serial import i2c  # Import the I2C interface from luma library
from luma.oled.device import ssd1306  # Import the SSD1306 OLED device from luma library
from PIL import Image, ImageDraw, ImageFont  # Import necessary modules from PIL library

# Set up the I2C interface
serial = i2c(port=1, address=0x3c)  # Initialize the I2C serial interface with the correct port and address

# Initialize the OLED display
device = ssd1306(serial)  # Initialize the OLED device using the I2C serial interface

# Create an image buffer
image = Image.new("1", (device.width, device.height))  # Create a blank 1-bit image buffer matching the OLED display size
draw = ImageDraw.Draw(image)  # Create a drawing object to draw on the image buffer

# Load a font (optional)
font = ImageFont.load_default()  # Load the default font provided by PIL (you can use a custom font if needed)

# Display text
draw.text((10, 10), "Hello, World!", fill="white", font=font)  # Draw "Hello, World!" text on the image buffer at position (10, 10) in white color using the loaded font

# Update the display
device.display(image)  # Update the OLED display with the content of the image buffer
