# ocr_test_advanced.py
import pytesseract
import mss
import mss.tools
import time
import numpy as np
from PIL import Image

print("--- Advanced OCR Test Script using MSS ---")
print("This script will scan a defined area of your screen in 5 seconds.")

# IMPORTANT: Define the part of the screen you want to read.
# This is a dictionary: {"top": top_y, "left": left_x, "width": width, "height": height}
# You MUST adjust these coordinates to fit your screen.
monitor_area = {"top": 100, "left": 100, "width": 700, "height": 300}

try:
    # Countdown so you have time to position your text
    for i in range(5, 0, -1):
        print(f"Scanning in {i}...")
        time.sleep(1)

    print("\nScanning screen area...")

    # 1. Use the MSS library to take a screenshot
    with mss.mss() as sct:
        # Grab the data
        sct_img = sct.grab(monitor_area)

        # Create an Image
        screenshot = Image.frombytes("RGB", sct_img.size, sct_img.bgra, "raw", "BGRX")

    # Optional: save the screenshot to see what the script is seeing.
    screenshot.save("capture_mss.png")
    print("Screenshot saved as 'capture_mss.png'")

    # 2. Use Tesseract to extract text from the screenshot image.
    extracted_text = pytesseract.image_to_string(screenshot)

    # 3. Print the results.
    print("\n--- OCR Result ---")
    if extracted_text.strip():
        print("Detected Text:")
        print(extracted_text)
    else:
        print("No text was detected in the specified area.")
    print("--------------------")

except Exception as e:
    print(f"\n[ERROR] An error occurred: {e}")
    print("This can happen if you are connected via SSH without a graphical forward.")
    print("Please ensure you are running this script from a terminal on the main desktop session.")
