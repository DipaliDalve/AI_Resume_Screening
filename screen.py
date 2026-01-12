import streamlit as st
from utils import extract_text, preprocess_text, calculate_similarity, extract_skills
from skills import SKILLS

st.set_page_config(page_title="AI Resume Screening", layout="centered")

st.title("📄 AI Resume Screening & Skill Gap Analyzer")
st.write("Upload your resume and paste Job Description to analyze skill match.")

# Upload resume
resume_file = st.file_uploader("Upload Resume (PDF or DOCX)", type=["pdf", "docx"])

# Job description input
job_description = st.text_area("Paste Job Description Here", height=200)

if st.button("Analyze Resume"):
    if resume_file and job_description:
        # Extract resume text
        resume_text = extract_text(resume_file)
        resume_clean = preprocess_text(resume_text)
        jd_clean = preprocess_text(job_description)

        # Extract skills
        resume_skills = extract_skills(resume_clean, SKILLS)
        jd_skills = extract_skills(jd_clean, SKILLS)

        # Calculate similarity
        match_score = calculate_similarity(resume_clean, jd_clean)

        # Skill gap
        missing_skills = list(set(jd_skills) - set(resume_skills))

        st.success("Analysis Completed ✅")

        st.subheader("📊 Resume Match Score")
        st.write(f"**{round(match_score * 100, 2)} %**")

        st.subheader("✅ Skills Found in Resume")
        st.write(resume_skills if resume_skills else "No skills detected")

        st.subheader("❌ Missing Skills (Skill Gap)")
        st.write(missing_skills if missing_skills else "No missing skills 🎉")

        st.subheader("📌 Recommendation")
        if match_score > 0.7:
            st.write("Strong resume match. Minor improvements suggested.")
        elif match_score > 0.4:
            st.write("Average match. Consider improving missing skills.")
        else:
            st.write("Low match. Significant skill improvement needed.")

    else:
        st.warning("Please upload resume and enter job description.")

