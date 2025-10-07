# analyzer.py

# Define keywords and patterns for different scam tactics
# analyzer.py

# analyzer.py

# This is the dictionary that was missing. It must be at the top of the file.
SCAM_PATTERNS = {
    "URGENCY": {
        "keywords": ["urgent", "right now", "immediately", "need help now", "no time", "quick"],
        "score": 15
    },
    "EMOTIONAL_MANIPULATION": {
        "keywords": ["my love", "darling", "so beautiful", "only you can help", "trust me", "soulmate"],
        "score": 10
    },
    "FINANCIAL_REQUEST": {
        "keywords": ["money", "gift card", "fee", "wire transfer", "bank details", "financial help", "crypto"],
        "score": 25
    },
    "ISOLATION": {
        "keywords": ["don't tell anyone", "keep this secret", "just between us"],
        "score": 20
    },
    "SUSPICIOUS_BEHAVIOR": {
    "keywords": ["overseas", "soldier", "oil rig", "can't video call", "broken camera", "inheritance"],
    "score": 15
    }
}

def load_scam_phrases(filename="scam_phrases.txt"):
    """Loads a list of scam phrases from a text file."""
    try:
        with open(filename, "r") as f:
            return [line.strip().lower() for line in f if line.strip()]
    except FileNotFoundError:
        return []

def analyze_text(text):
    """Analyzes text for keywords and known scam phrases."""
    total_score = 0
    found_flags = []
    found_phrases = []
    lower_text = text.lower()
    
    # 1. Check for keywords using the SCAM_PATTERNS dictionary
    for flag, details in SCAM_PATTERNS.items():
        for keyword in details["keywords"]:
            if keyword in lower_text:
                total_score += details["score"]
                if flag not in found_flags:
                    found_flags.append(flag)

    # 2. Check for known scam phrases from our file
    scam_phrases = load_scam_phrases()
    for phrase in scam_phrases:
        if phrase in lower_text:
            total_score += 30
            if "KNOWN_SCAM_PHRASE" not in found_flags:
                found_flags.append("KNOWN_SCAM_PHRASE")
            found_phrases.append(phrase)
    
    return {"score": total_score, "flags": found_flags, "phrases": found_phrases}

# Test block
if __name__ == "__main__":
    test_message = "My love, I urgently need your financial help because I need money for a plane ticket. Please keep this secret."
    result = analyze_text(test_message)
    print(f"Analysis Result: {result}")
