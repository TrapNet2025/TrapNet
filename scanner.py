# scanner.py
import pytesseract
import time
import os
from PIL import ImageGrab
from hybrid_analyzer import analyze_hybrid # Import our powerful hybrid analyzer

# --- Configuration ---
# DEFINE THE AREA OF THE SCREEN TO WATCH.
# This is the most important part to configure.
# It's a box defined by (left_x, top_y, right_x, bottom_y).
# You will need to figure out the coordinates of the chat window you want to watch.
# A full HD screen is 1920x1080. A small box in the middle might be:
# BBOX = (800, 300, 1400, 900)
BBOX = (100, 100, 800, 800) # IMPORTANT: You MUST adjust this for your screen!

# --- Main Scanning Loop ---
def start_scanning():
    print("--- Real-time Scanner Initialized ---")
    print(f"Watching screen area: {BBOX}")
    print("Press Ctrl+C to stop.")

    # A variable to hold the text from the last scan to avoid re-analyzing the same text
    last_text = ""

    while True:
        try:
            # 1. Take a screenshot of the defined bounding box
            screenshot = ImageGrab.grab(bbox=BBOX)
            
            # 2. Use Tesseract to extract text from the screenshot
            # We use a config option to help Tesseract understand the layout of a chat.
            text = pytesseract.image_to_string(screenshot, config='--psm 6').strip()

            # 3. Analyze only if the text is new and not empty
            if text and text != last_text:
                print("\n--- New Text Detected ---")
                print(f"Text: {text}")

                # 4. Feed the new text into our hybrid analyzer
                result = analyze_hybrid(text)
                prediction = result["prediction"]
                probability = result["probability"]
                matched_phrase = result["matched_phrase"]

                # 5. Print a clear alert if a scam is detected
                if "Scam" in prediction or "High Risk" in prediction:
                    print("\n!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!")
                    print("          ALERT DETECTED         ")
                    print("!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!")
                    if matched_phrase:
                        print(f"Reason: Known Scam Phrase Matched -> '{matched_phrase}'")
                        print("Confidence: 100%")
                    else:
                        print(f"Reason: ML Model detected high risk.")
                        print(f"Confidence: {probability * 100:.2f}%")
                    print("---------------------------------\n")

                # Update the last_text to the current text
                last_text = text

            # Wait for a few seconds before scanning again to save resources
            time.sleep(5)

        except KeyboardInterrupt:
            print("\nScanner stopped by user.")
            break
        except Exception as e:
            print(f"An error occurred: {e}")
            time.sleep(10) # Wait a bit longer if an error occurs

if __name__ == '__main__':
    # Make sure the ML model files exist before starting
    if not os.path.exists('trapnet_model.joblib'):
        print("[ERROR] Model file 'trapnet_model.joblib' not found.")
        print("Please run 'python train_model.py' first.")
    else:
        start_scanning()
