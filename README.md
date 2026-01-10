<<<<<<< HEAD
# 🛡️ TrapNet: Romance Scam Detector MVP

This project is a simple but powerful tool to detect potential romance and confidence scams in text messages. It analyzes text for common scam tactics and calculates a risk score.

## How it Works

TrapNet uses a two-layer detection engine:
1.  **Keyword Analysis:** It scans for keywords related to common scam tactics like urgency, emotional manipulation, and financial requests.
2.  **Pattern Database:** It checks the text against a database of full phrases and sentences (`scam_phrases.txt`) that are known to be used in scams.

## How to Run the App

1.  **Prerequisites:** Python 3 and `venv`.
2.  **Clone/Download:** Get the project files.
3.  **Setup Environment:**
    ```bash
    python3 -m venv venv
    source venv/bin/activate
    pip install -r requirements.txt
    ```
4.  **Run the web app:**
    ```bash
    streamlit run app.py
    ```

## Files in this Project

- `app.py`: The main Streamlit web application file.
- `analyzer.py`: The core analysis engine that contains all the detection logic.
- `scam_phrases.txt`: The database of known scam phrases.
- `requirements.txt`: A list of the Python libraries needed to run the project.
=======
# TrapNet
coordinated honey trapping detection
>>>>>>> 7923d0591e4b57cee5609b57c7fbf0f669667887
