import streamlit as st
from src.predict import predict_url

# UI Configuration
st.set_page_config(page_title="Phishing URL Detector", layout="centered")

# Title
st.title("🔎 Phishing Website Detection Tool")
st.markdown("Check if a URL is legitimate or potentially phishing.")

# Input box
url_input = st.text_input("Enter URL to check:", "")

# Button
if st.button("Analyze"):
    if url_input.strip() == "":
        st.warning("Please enter a URL.")
    else:
        try:
            result = predict_url(url_input)
            if result == "Phishing":
                st.error("⚠️ Warning: Phishing URL Detected!")
            else:
                st.success("✅ This URL appears to be Legitimate.")
        except Exception as e:
            st.error("❌ An error occurred while analyzing the URL.")
            st.exception(e)

# Disclaimer
with st.expander("Disclaimer"):
    st.write("""
    ⚠️ This tool uses a machine learning model trained on a dataset of URLs to identify phishing attempts.
    While it helps raise awareness and detect suspicious URLs, it is not 100% accurate.
    **Always double-check suspicious links using trusted sources.**
    """)
