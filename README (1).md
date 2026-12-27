# TrapNet

**A Streamlit app for spotting romance scam phrases and spam in individual messages.**

![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?logo=streamlit&logoColor=white)
![scikit-learn](https://img.shields.io/badge/scikit--learn-F7931E?logo=scikitlearn&logoColor=white)

Paste a message into TrapNet to see which rule it triggers and what language deserves a closer look. The app highlights four social engineering tactics — emotional manipulation, financial requests, urgency, and isolation. A TF-IDF and Multinomial Naive Bayes classifier supplies a separate SMS spam score.

[Quick start](#quick-start) · [Try the demo](#try-the-demo) · [Detection logic](#detection-logic) · [Evaluation](#evaluation)

## Try the demo

Paste this message and select **Analyze Text**.

> Darling, can you buy me a Steam gift card?

| Report field | Result |
| --- | --- |
| Verdict | **Critical Risk** |
| Matched phrase | `can you buy me a steam gift card` |
| Indicators | Emotional Manipulation, Financial Request |

“Darling” triggers the emotional indicator, and “gift card” triggers the financial indicator. The longer phrase determines the verdict. Compare these examples to see why the distinction matters.

| Message | Verdict | Explanation |
| --- | --- | --- |
| Claim your prize today. | High Risk | The keyword list checks `prize` before `claim`. |
| Please send money right now. | Low Risk | Financial Request and Urgency are flagged, but neither determines the verdict. |
| Let's meet at six. | Low Risk | No rules or indicators match. |

> **Low Risk means no priority rule matched.** A suspicious request can still receive this label. TrapNet evaluates one message at a time and cannot verify a sender’s identity or establish coordination across accounts.

## Quick start

Use Python 3.11 or 3.12 in a virtual environment. Run these commands from Bash on Linux, macOS, or WSL.

```bash
git clone https://github.com/TrapNet2025/TrapNet.git
cd TrapNet
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m pip install scikit-learn joblib
python train_model.py
python -m streamlit run app.py
```

On Windows PowerShell, create the environment with `py -3.11 -m venv .venv` and activate it with `.\.venv\Scripts\Activate.ps1`. Continue with the pip commands above.

Open the URL printed by Streamlit, usually [http://localhost:8501](http://localhost:8501). Training and inference run locally without an API key.

**Why the extra install and training steps?** The current dependency list omits scikit-learn and joblib. Training creates `trapnet_model.joblib` and `tfidf_vectorizer.joblib` in the project directory. Load only trusted joblib files. To rebuild both artifacts, rerun the training script and restart Streamlit.

## Detection logic

```mermaid
flowchart TD
    A[Message] --> B[Normalize text]
    A --> C[TF-IDF and Naive Bayes]
    B --> D[Collect contextual flags]
    B --> E{Known phrase found?}
    E -->|Yes| F[Critical Risk]
    E -->|No| G{Spam keyword found?}
    G -->|Yes| H[High Risk]
    G -->|No| I[Low Risk]
    F --> J[Streamlit report]
    H --> J
    I --> J
    D --> J
    C -->|Score only| J
```

1. **Normalize the input.** The analyzer lowercases text, standardizes apostrophes, trims whitespace, and removes selected trailing punctuation.
2. **Collect indicators.** Keyword groups flag language such as “my love,” “wire transfer,” “immediately,” and “keep this secret.” Multiple flags can appear together.
3. **Apply rules in priority order.** The first matching substring in [scam_phrases.txt](scam_phrases.txt) wins. Otherwise, the analyzer checks whole-word spam keywords. If neither matches, the verdict defaults to Low Risk.

### Reading the confidence bar

The classifier estimates the probability of the SMS spam class. The interface adjusts the displayed percentage according to the rule verdict.

| Verdict | Displayed percentage |
| --- | --- |
| Critical Risk | Fixed at 100% |
| High Risk | Fixed at 95% |
| Low Risk | Model score up to 50%. Scores above 50% display as 49%. |

The metric labels values above 90% as Critical, so a High Risk verdict can appear alongside a Critical confidence label. If the model files are missing or scoring fails, the analyzer defaults to 0. These percentages should never be read as the probability that a person is committing fraud.

## Evaluation

[train_model.py](train_model.py) maps `ham` and `spam` to binary labels, splits the data 80/20 with `random_state=42`, fits TF-IDF on the training messages, and trains a Multinomial Naive Bayes classifier. The script prints accuracy, precision, recall, and F1.

| Check on the bundled dataset | Result |
| --- | ---: |
| Message rows | 792 |
| Distinct message texts | 56 |
| Test rows with identical text in training | 159 of 159 |

The classifier scored 100% on this split, but every test message had already appeared in training. This run cannot establish accuracy on unseen messages. It also evaluates only the SMS classifier, while the app’s final verdict comes from rules.

## Project files

| File | Purpose |
| --- | --- |
| [app.py](app.py) | Streamlit input, verdict, indicators, and confidence display |
| [hybrid_analyzer.py](hybrid_analyzer.py) | Text normalization, phrase matching, indicator flags, and model inference |
| [scam_phrases.txt](scam_phrases.txt) | Editable phrase list, one phrase per line |
| [train_model.py](train_model.py) | Model training, evaluation, and artifact generation |
| [SMSSpamCollection.tsv](SMSSpamCollection.tsv) | Tab-separated SMS labels and messages |
| [requirements.txt](requirements.txt) | Pinned application dependencies |

Run the app from the repository root so it can locate the phrase list and model files. Restart Streamlit after editing the phrase list because the analyzer loads it at startup.

## Next steps

- [ ] Group duplicate messages before splitting and evaluate on independently collected examples.
- [ ] Display the raw spam score separately from the rule verdict and show when scoring is unavailable.
- [ ] Test paraphrased requests, harmless uses of words like “free,” and messages with several indicators but no phrase match.
- [ ] Evaluate the complete rule engine on labeled romance scam and legitimate conversations.
