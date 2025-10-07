import joblib
import os
import re

# This version uses a simpler, more reliable normalization technique.

# --- Global Variables ---
model = None
vectorizer = None
known_scam_phrases = []
general_spam_keywords = ["winner", "prize", "claim", "free", "won", "verify", "congratulations", "jackpot", "reward", "urgent"]

# NEW: Dictionary of specific scam indicators and their keywords
SCAM_PATTERNS = {
    "EMOTIONAL_MANIPULATION": {"keywords": ["my love", "darling", "beautiful", "soulmate", "destiny", "fallen for you", "can't stop thinking about you", "never felt this way"]},
    "FINANCIAL_REQUEST": {"keywords": ["money", "gift card", "fee", "wire transfer", "bank details", "financial help", "crypto", "loan"]},
    "URGENCY": {"keywords": ["urgent", "right now", "immediately", "need help", "quickly"]},
    "ISOLATION": {"keywords": ["don't tell anyone", "keep this secret", "just between us"]}
}

def clean_text_for_matching(text):
    """A simpler, more reliable cleaning function for matching."""
    lower_text = text.lower().replace("’", "'").replace("`", "'").replace("‘", "'")
    return lower_text.strip().rstrip('.?,!')

def load_assets():
    """Safely loads all required files."""
    global model, vectorizer, known_scam_phrases
    try:
        MODEL_PATH = 'trapnet_model.joblib'
        VECTORIZER_PATH = 'tfidf_vectorizer.joblib'
        if os.path.exists(MODEL_PATH) and os.path.exists(VECTORIZER_PATH):
            model = joblib.load(MODEL_PATH)
            vectorizer = joblib.load(VECTORIZER_PATH)
        else:
            print("[ANALYZER WARNING] ML model files not found. Run train_model.py.")

        if os.path.exists("scam_phrases.txt"):
            with open("scam_phrases.txt", "r") as f:
                known_scam_phrases = [clean_text_for_matching(line) for line in f if line.strip()]
        else:
            print("[ANALYZER WARNING] scam_phrases.txt not found.")
            
    except Exception as e:
        print(f"FATAL ERROR DURING ASSET LOADING: {e}")

load_assets()

def analyze_hybrid(text):
    """This definitive version uses a strict, rules-first logic."""
    cleaned_input = clean_text_for_matching(text)
    
    final_prediction = "Low Risk"
    matched_rule = None
    found_flags = [] # NEW: List to hold found indicators

    # Calculate ML score for context
    ml_probability = 0.0
    if model and vectorizer:
        try:
            text_tfidf = vectorizer.transform([text])
            probability_raw = model.predict_proba(text_tfidf)[0]
            if len(probability_raw) > 1:
                ml_probability = probability_raw[1]
        except:
            ml_probability = 0.0

    # --- NEW: Check for detailed indicator flags ---
    # This runs for every message to provide context.
    for flag, details in SCAM_PATTERNS.items():
        for keyword in details["keywords"]:
            if keyword in cleaned_input:
                if flag not in found_flags:
                    found_flags.append(flag)

    # --- Level 1 Check: High-Priority Romance Scam Phrases (Overrides everything) ---
    for phrase in known_scam_phrases:
        if phrase in cleaned_input:
            final_prediction = "High Risk - Known Scam Phrase"
            matched_rule = phrase
            return {
                "prediction": final_prediction,
                "ml_score": ml_probability,
                "matched_rule": matched_rule,
                "found_flags": found_flags
            }

    # --- Level 2 Check: Obvious General Spam Keywords ---
    for keyword in general_spam_keywords:
        if re.search(r'\b' + re.escape(keyword) + r'\b', cleaned_input):
            final_prediction = "High Risk - Spam Keyword"
            matched_rule = keyword
            break

    return {
        "prediction": final_prediction,
        "ml_score": ml_probability,
        "matched_rule": matched_rule,
        "found_flags": found_flags
    }

