# Smart Resume Analyzer & Skill Gap Identifier

A web application that analyzes student resumes, identifies skills, compares them with job role requirements, and provides eligibility status with learning recommendations.

**Final Year Mini Project** | Python + Flask + SQLite + Bootstrap

---

## Features

- Upload resume in **PDF** or **DOCX** format
- Select from 6 job roles (Java Developer, Python Developer, Data Analyst, etc.)
- Automatic skill extraction from resume text
- Skill gap analysis with match percentage
- **Eligible / Not Eligible** verdict (60% threshold)
- Personalized learning recommendations for missing skills
- Analysis history stored in SQLite database

---

## Installation

```bash
cd smart_resume_analyzer
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python app.py
```

Open **http://localhost:5000** in your browser.

---

## How Eligibility Works

1. Resume is parsed and skills are extracted using keyword matching
2. Extracted skills are compared against required skills for the selected job role
3. Match percentage = (matched skills / total required skills) x 100
4. If match >= 60% → **ELIGIBLE**
5. If match < 60% → **NOT ELIGIBLE** + learning recommendations
