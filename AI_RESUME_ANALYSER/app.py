
import streamlit as st

st.set_page_config(
    page_title="AI Resume Analyzer",
    page_icon="📄",
    layout="wide"
)

st.title("📄 AI Resume Analyzer")
st.subheader("Smart Resume Screening System")

st.write("Welcome to AI Resume Analyzer!")

name = st.text_input("Enter Your Name")

resume = st.file_uploader(
    "Upload Your Resume",
    type=["pdf", "docx"]
)

job = st.text_area("Enter Job Description")

if st.button("Analyze Resume"):
    st.success("Resume Uploaded Successfully!")
    st.write("Candidate Name:", name)
    st.write("Resume Analysis Started!")
