import streamlit as st

from common import AUTHOR, CONTACT_EMAIL, page_header

st.set_page_config(page_title=f"Bio · {AUTHOR}", layout="wide")
page_header("Professional Bio")

PROGRAM = "Data Science & Machine Learning · MSU Denver"
SUMMARY = (
    "I am a Data Science and Machine Learning student at MSU Denver who enjoys turning messy "
    "data into clear, honest stories. "
    "My interests sit where machine learning meets visualization: "
    "I like asking a sharp question first, then choosing the simplest chart that answers it. "
    "I work mainly in Python with pandas, Plotly and Streamlit, and I care about building "
    "tools that non-specialists can explore on their own. "
    "I'm currently looking for opportunities in data science and machine learning."
)
HIGHLIGHTS = [
    "**Program:** Data Science & Machine Learning, MSU Denver",
    "**Coursework:** DSML 2120 Data Visualization",
    "**Tools:** Python, pandas, Plotly, Streamlit, Git/GitHub",
    "**Built:** this multi-page Streamlit portfolio with an interactive dashboard",
    "**Practice:** EDA, the 5E data-questioning cycle, paper prototyping before coding",
]

# ---------- Layout ----------
st.subheader(AUTHOR)
st.markdown(f"*{PROGRAM}*")
st.write(SUMMARY)
st.markdown(f"Email: [{CONTACT_EMAIL}](mailto:{CONTACT_EMAIL})")

st.markdown("### Highlights")
for item in HIGHLIGHTS:
    st.markdown(f"- {item}")

st.markdown("### My visualization philosophy")
st.markdown(
    """
    - **Clarity first.** Every chart answers one stated question, with labeled axes and units.
    - **Accessible by default.** I use color-blind-safe palettes (Okabe–Ito), good contrast,
      and plain-language guides so anyone can read the chart.
    - **Honest scales.** No truncated bars or cherry-picked ranges; I show where data is missing.
    - **Describe, don't overclaim.** I report what the data shows and flag its limits
      instead of implying causes.
    """
)

