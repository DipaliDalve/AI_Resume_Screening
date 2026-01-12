# AI Resume Screening & Skill Gap Analyzer

An AI-powered web application that automatically analyzes resumes and matches them with job descriptions using NLP and Machine Learning. The system calculates a resume match score and identifies missing skills to help candidates improve job readiness.

---

## 🚀 Features
- Resume parsing (PDF & DOCX)
- Job Description analysis
- Skill extraction using NLP
- Resume–JD similarity score (TF-IDF + Cosine Similarity)
- Skill gap identification
- Interactive Streamlit UI

---

## 🧠 Problem Statement
Recruiters manually screen hundreds of resumes, which is time-consuming and biased. Candidates also lack feedback on missing skills. This project automates resume screening and provides transparent skill-gap analysis.

---

## 🛠 Tech Stack
- **Language:** Python  
- **Web App:** Streamlit  
- **NLP:** NLTK  
- **ML:** Scikit-learn  
- **Resume Parsing:** PyPDF2, python-docx  

---

## ⚙️ How It Works
1. User uploads resume
2. User enters job description
3. Resume text is extracted and cleaned
4. Skills are extracted using NLP
5. Resume and JD are compared using TF-IDF
6. Match score and missing skills are displayed

---

## ▶️ Run Locally
```bash
pip install -r requirements.txt
streamlit run screen.py
