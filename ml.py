import joblib

# --- Load the trained model and vectorizer from disk ---
# This happens only once when the script starts.
try:
    model = joblib.load('trapnet_model.joblib')
    vectorizer = joblib.load('tfidf_vectorizer.joblib')
    print("ML model and vectorizer loaded successfully.")
except FileNotFoundError:
    print("\n[ERROR] Model files not found!")
    print("Please run 'python train_model.py' first to train and create the model files.")
    model = None
    vectorizer = None

def analyze_text_with_ml(text):
    """
    Analyzes a given text using the pre-trained machine learning model.
    Returns the prediction and the probability of it being a scam.
    """
    if not model or not vectorizer:
        return {"prediction": "Error", "probability": 0}

    # The input text must be in a list or array for the vectorizer
    text_vector = vectorizer.transform([text])
    
    # Make the prediction (0 for legitimate, 1 for scam)
    prediction_code = model.predict(text_vector)[0]
    
    # Get the probabilities for each class
    probabilities = model.predict_proba(text_vector)[0]
    
    # Find the probability of the message being a scam (class 1)
    scam_probability = probabilities[1]

    prediction_text = "Scam" if prediction_code == 1 else "Legitimate"

    return {
        "prediction": prediction_text,
        "probability": scam_probability
    }

# --- Test the function ---
if __name__ == '__main__':
    test_scam = "URGENT! You have won a 1 week FREE membership in our £100,000 Prize Jackpot! Txt CLAIM to 81010"
    test_legit = "Hey, are you free for dinner tomorrow evening?"
    
    print(f"\nAnalyzing scam message: '{test_scam}'")
    print(analyze_text_with_ml(test_scam))
    
    print(f"\nAnalyzing legitimate message: '{test_legit}'")
    print(analyze_text_with_ml(test_legit))
