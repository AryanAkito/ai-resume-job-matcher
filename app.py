import streamlit as st
import re
from collections import Counter

st.set_page_config(page_title="AI Resume–Job Matcher", page_icon="📄", layout="centered")

st.title("📄 AI Resume–Job Matcher")
st.write("Upload your resume and paste a job description to check compatibility.")

# --- Input section ---
uploaded_resume = st.file_uploader("Upload Resume (TXT or PDF)", type=["txt", "pdf"])
job_description = st.text_area("Paste Job Description Here")

if uploaded_resume and job_description:
    # Read resume text
    if uploaded_resume.type == "application/pdf":
        from PyPDF2 import PdfReader
        pdf = PdfReader(uploaded_resume)
        resume_text = " ".join([page.extract_text() for page in pdf.pages if page.extract_text()])
    else:
        resume_text = uploaded_resume.read().decode("utf-8")

    # Preprocess text
    def preprocess(text):
        text = text.lower()
        text = re.sub(r"[^a-zA-Z0-9\s]", " ", text)
        return text.split()

    resume_words = preprocess(resume_text)
    jd_words = preprocess(job_description)

    # Calculate overlap
    resume_counter = Counter(resume_words)
    jd_counter = Counter(jd_words)
    common = set(resume_counter.keys()) & set(jd_counter.keys())

    overlap_score = len(common) / len(set(jd_words)) * 100

    # --- Output section ---
    st.subheader("📊 Match Results")
    st.metric("Compatibility Score", f"{overlap_score:.2f}%")

    st.write("✅ **Skills/Keywords Found in Both:**")
    st.write(", ".join(sorted(list(common))) if common else "None")

    missing = set(jd_words) - set(resume_words)
    st.write("⚠️ **Missing Important Skills/Keywords:**")
    st.write(", ".join(sorted(list(missing))[:20]) if missing else "None")

    # Tailored summary
    st.subheader("📝 Tailored Summary")
    st.write(
        f"This resume matches **{overlap_score:.1f}%** of the job description keywords. "
        f"It highlights strengths in {', '.join(list(common)[:5]) if common else 'general skills'}, "
        f"while areas such as {', '.join(list(missing)[:5]) if missing else 'advanced domain expertise'} "
        f"could be emphasized more."
  )
