import streamlit as st
import os
import sys

CURRENT_DIR = os.path.dirname(os.path.abspath(__file__))
SRC_DIR = os.path.join(CURRENT_DIR, "src")

if SRC_DIR not in sys.path:
    sys.path.append(SRC_DIR)

from summarizer import summarize

st.set_page_config(
    page_title="NLP Auto Summarizer",
    layout="wide"
)

st.title("NLP Auto Summarizer")
st.write("วางข้อความข่าวหรือบทความภาษาไทยหลายย่อหน้า")

text = st.text_area(
    "Input Thai Text",
    height=300
)

ratio = st.slider(
    "Summary Ratio",
    min_value=0.1,
    max_value=0.9,
    value=0.35,
    step=0.05
)

if st.button("Generate Summary"):
    if text.strip():
        summary = summarize(text, ratio)

        st.subheader("Summary Result")
        st.write(summary)
    else:
        st.warning("กรุณาใส่ข้อความก่อน")