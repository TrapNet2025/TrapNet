# ocr_test.py
import pytesseract
from PIL import ImageGrab
import time

print("--- OCR Test Script ---")
print("This script will scan a defined area of your screen in 5 seconds.")

# IMPORTANT: Define the part of the screen you want to read.
# This is a bounding box: (left_x, top_y, right_x, bottom_y)
# You MUST adjust these coordinates to fit your screen.
# For example, on a 1920x1080 screen, this captures a box near the top-left.
BBOX = (100, 100, 800, 400) 

try:
    # Countdown so you have time to position your text
    for i in range(5, 0, -1):
        print(f"Scanning in {i}...")
        time.sleep(1)

    print("\nScanning screen area...")

    # 1. Take a screenshot of the specified area.
    screenshot = ImageGrab.grab(bbox=BBOX)

    # Optional: save the screenshot to see what the script is seeing.
    screenshot.save("capture.png")
    print("Screenshot saved as 'capture.png'")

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
    print("Please ensure Tesseract is installed and that you are running on a graphical desktop session.")
