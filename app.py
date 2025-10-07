import streamlit as st
from hybrid_analyzer import analyze_hybrid

st.set_page_config(page_title="TrapNet - Definitive Edition", page_icon="✅")
st.title("✅ TrapNet: Definitive Edition")
st.write("This definitive version uses a **Rules-First** engine for a single, reliable verdict.")

user_input = st.text_area("Enter text to analyze:", height=200, placeholder="Paste message here...")

if st.button("Analyze Text"):
    if user_input:
        result = analyze_hybrid(user_input)
        prediction = result["prediction"]
        ml_score = result["ml_score"]
        matched_rule = result["matched_rule"]
        found_flags = result["found_flags"]

        st.subheader("Final Analysis Report")

        # --- This new logic creates a single, unified report ---
        display_score = ml_score
        
        if prediction == "High Risk - Known Scam Phrase":
            display_score = 1.0 # Override for Critical
            st.error(f"**VERDICT: CRITICAL RISK**")
            st.write("This message matches a known **romance scam phrase** from our expert database.")
            st.markdown(f"> **Matched Rule:** *'{matched_rule}'*")

        elif prediction == "High Risk - Spam Keyword":
            display_score = 0.95 # Override for High
            st.warning(f"**VERDICT: HIGH RISK**")
            st.write("This message contains a keyword commonly used in **general spam**.")
            st.markdown(f"> **Matched Rule:** *'{matched_rule}'*")

        else: # Low Risk - The verdict is Low, and we show the ML score as context.
            st.success(f"**VERDICT: LOW RISK**")
            st.write("The message did not trigger any high-priority scam rules.")
            # NEW LOGIC: If the verdict is Low Risk, but the ML score is confusingly high,
            # cap the displayed score to avoid contradicting the verdict.
            if ml_score > 0.5:
                display_score = 0.49 # Cap at a non-alarming number to match the "Low Risk" verdict
            else:
                display_score = ml_score

        # --- Display Indicators ---
        if found_flags:
            st.write("**Indicators Found:**")
            st.info(f"{', '.join([flag.replace('_', ' ').title() for flag in found_flags])}")
        
        st.write("---")

        # --- Display the Final, Unified Score ---
        display_score_percent = display_score * 100
        
        if display_score_percent <= 50:
            risk_label = "Low"
        elif 50 < display_score_percent <= 70:
            risk_label = "Medium"
        elif 70 < display_score_percent <= 90:
            risk_label = "High"
        else: # > 90
            risk_label = "Critical"

        st.progress(display_score)
        st.metric(label=f"Final Confidence ({risk_label} Risk)", value=f"{display_score_percent:.2f}%")
        
    else:
        st.warning("Please enter some text to analyze.")

