import pandas as pd
import joblib
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.metrics import accuracy_score, classification_report

def train():
    """Loads data, trains a model, and saves it."""
    print("--- Starting Model Training ---")
    
    # 1. Load Dataset
    try:
        print("Step 1/7: Loading dataset...")
        df = pd.read_csv('SMSSpamCollection.tsv', sep='\t', names=['label', 'message'])
    except FileNotFoundError:
        print("\n[ERROR] SMSSpamCollection.tsv not found!")
        print("Please make sure the dataset file is in the same directory as this script.")
        return # Exit the function if the file isn't found

    # 2. Preprocess Data
    print("Step 2/7: Preprocessing data...")
    df['label'] = df['label'].map({'ham': 0, 'spam': 1})
    X = df['message']
    y = df['label']

    # 3. Split Data
    print("Step 3/7: Splitting data into training and testing sets...")
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

    # 4. Vectorize Text
    print("Step 4/7: Vectorizing text data with TF-IDF...")
    tfidf_vectorizer = TfidfVectorizer(stop_words='english', lowercase=True)
    X_train_tfidf = tfidf_vectorizer.fit_transform(X_train)
    X_test_tfidf = tfidf_vectorizer.transform(X_test)

    # 5. Train Model
    print("Step 5/7: Training the Naive Bayes classifier...")
    model = MultinomialNB()
    model.fit(X_train_tfidf, y_train)
    print("Model training complete.")

    # 6. Evaluate Model
    print("Step 6/7: Evaluating model performance...")
    y_pred = model.predict(X_test_tfidf)
    accuracy = accuracy_score(y_test, y_pred)
    print("\n--- MODEL EVALUATION REPORT ---")
    print(f"Accuracy on Test Set: {accuracy * 100:.2f}%")
    print("\nClassification Report:")
    print(classification_report(y_test, y_pred, target_names=['Legitimate', 'Spam/Scam']))
    print("---------------------------------\n")

    # 7. Save Model and Vectorizer
    print("Step 7/7: Saving the trained model and vectorizer...")
    joblib.dump(model, 'trapnet_model.joblib')
    joblib.dump(tfidf_vectorizer, 'tfidf_vectorizer.joblib')
    print("Files saved: 'trapnet_model.joblib' and 'tfidf_vectorizer.joblib'")
    print("--- Training Finished Successfully ---")

if __name__ == '__main__':
    train()

