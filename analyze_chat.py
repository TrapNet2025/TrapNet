import os

# Path to shared folder inside WSL
INPUT_PATH = "/mnt/c/TrapNet/shared/chat_text.txt"

# Example scammy keywords
SUSPICIOUS_KEYWORDS = [
    "i love you", "trust me", "don't tell anyone",
    "send me", "money", "private", "special for you"
]

def analyze_text(text):
    flagged = []
    lower_text = text.lower()
    for word in SUSPICIOUS_KEYWORDS:
        if word in lower_text:
            flagged.append(word)
    return flagged

if __name__ == "__main__":
    if not os.path.exists(INPUT_PATH):
        print("❌ No chat text file found. Run capture_chat.py first.")
    else:
        with open(INPUT_PATH, "r", encoding="utf-8") as f:
            chat_text = f.read()
        
        print("📝 Extracted Chat:")
        print(chat_text)

        issues = analyze_text(chat_text)
        if issues:
            print("⚠️ Suspicious phrases detected:", issues)
        else:
            print("✅ No suspicious patterns found.")
