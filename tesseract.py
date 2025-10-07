import pyautogui
import pytesseract
from PIL import Image

# Set Tesseract path if needed (Linux usually finds it automatically)
# pytesseract.pytesseract.tesseract_cmd = r"/usr/bin/tesseract"

def capture_screen(region=None):
    """
    Captures the whole screen or a specific region.
    region format: (left, top, width, height)
    """
    screenshot = pyautogui.screenshot(region=region)
    screenshot.save("screenshot.png")

    text = pytesseract.image_to_string(screenshot)
    return text

if __name__ == "__main__":
    # Example: full screen
    extracted_text = capture_screen()

    # Example: region capture (x=100,y=200,width=600,height=400)
    # extracted_text = capture_screen(region=(100,200,600,400))

    print("📝 Extracted Text:")
    print(extracted_text)
