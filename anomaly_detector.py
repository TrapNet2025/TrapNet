import json
import re
from collections import Counter
from datetime import datetime

JSON_FILE = r"C:\TrapNet\shared\chat_log.json"
REPORT_FILE = r"C:\TrapNet\shared\anomaly_report.txt"

# Define suspicious patterns (expand later)
SUSPICIOUS_KEYWORDS = [
    "secret", "private", "photo", "alone", "trust me", "love you", "delete this",
    "don't tell", "send me", "video call", "share", "personal", "beautiful", "handsome"
]

def load_logs():
    with open(JSON_FILE, "r", encoding="utf-8") as f:
        return json.load(f)

def detect_keyword_anomalies(logs):
    flagged = []
    for entry in logs:
        text = entry["text"].lower()
        matched_keywords = [kw for kw in SUSPICIOUS_KEYWORDS if kw in text]
        if matched_keywords:
            flagged.append({
                "timestamp": entry["timestamp"],
                "text": entry["text"],
                "reason": f"Contains suspicious keywords: {', '.join(matched_keywords)}"
            })
    return flagged

def detect_repetition_anomalies(logs):
    texts = [entry["text"].strip().lower() for entry in logs]
    repeated = [text for text, count in Counter(texts).items() if count > 2]
    flagged = []
    for entry in logs:
        if entry["text"].strip().lower() in repeated:
            flagged.append({
                "timestamp": entry["timestamp"],
                "text": entry["text"],
                "reason": "Repeated suspicious message pattern"
            })
    return flagged

def generate_report(anomalies):
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open(REPORT_FILE, "w", encoding="utf-8") as f:
        f.write(f"=== TrapNet Anomaly Detection Report ===\n")
        f.write(f"Generated on: {now}\n\n")
        if not anomalies:
            f.write("✅ No suspicious activity detected.\n")
        else:
            for i, a in enumerate(anomalies, 1):
                f.write(f"[{i}] {a['timestamp']} - {a['reason']}\n")
                f.write(f"Text: {a['text']}\n\n")
    print(f"📄 Report generated at {REPORT_FILE}")

def main():
    logs = load_logs()
    anomalies = []

    anomalies.extend(detect_keyword_anomalies(logs))
    anomalies.extend(detect_repetition_anomalies(logs))

    generate_report(anomalies)

if __name__ == "__main__":
    main()
