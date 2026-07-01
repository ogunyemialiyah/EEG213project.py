import cv2
import numpy as np
import os

# This script converts your leaf image into a Digital Signal (Hexadecimal)
print("--- STARTING THE CONVERSION ---")

# 1. SETUP - Checking if the image exists
image_name = 'leaf.jpg'

if not os.path.exists(image_name):
    print(f"ERROR: I cannot find '{image_name}' in your folder.")
    print("Check your folder on the left. Is the image named exactly 'leaf.jpg'?")
else:
    print(f"Found {image_name}. Converting now...")

    # 2. READ: Turn the image to Grayscale (Black and White)
    img = cv2.imread(image_name, cv2.IMREAD_GRAYSCALE)

    # 3. SAMPLE: Resize to 128x128 pixels (This makes the simulation manageable)
    resized_img = cv2.resize(img, (128, 128))

    # 4. QUANTIZE: Save each pixel as a 2-digit Hexadecimal code
    with open('image_data.hex', 'w') as f:
        for row in resized_img:
            for pixel in row:
                f.write(f"{pixel:02x}\n")

    print("--------------------------------------------------")
    print("SUCCESS! 'image_data.hex' has been created.")
    print("You now have your Digital Signal ready for the FPGA.")
    print("--------------------------------------------------")
    