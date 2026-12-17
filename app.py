
import streamlit as st
import re
from pypdf import PdfReader

st.set_page_config(
    page_title="AI Resume Screening System",
    page_icon="📄",
    layout="wide"
)

# Skills database
SKILLS = [
    "Python", "Java", "JavaScript", "C", "C++", "SQL",
    "HTML", "CSS", "React", "Node.js", "Streamlit",
    "Pandas", "NumPy", "Machine Learning",
    "Deep Learning", "NLP", "Natural Language Processing",
    "Data Science", "Data Analysis", "MySQL", "MongoDB",
    "AWS", "Azure", "Git", "GitHub", "Linux",
    "Docker", "Cybersecurity", "Flask", "Django",
    "FastAPI", "PHP", "Power BI", "Excel",
    "TensorFlow", "PyTorch", "Scikit-learn"
]

def extract_resume_text(pdf_file):
    try:
        reader = PdfReader(pdf_file)
        text = ""

        for page in reader.pages:
            page_text = page.extract_text()
            if page_text:
                text += page_text + "\n"

        return text.strip()

    except Exception as e:
        return None

def extract_skills(text):
    if not text:
        return []

    found = []

    for skill in SKILLS:
        pattern = r"(?<!\w)" + re.escape(skill) + r"(?!\w)"

        if re.search(pattern, text, re.IGNORECASE):
            found.append(skill)

    # Treat NLP and Natural Language Processing as one skill
    if "Natural Language Processing" in found:
        found = [
            s for s in found
            if s != "NLP"
        ]

    return sorted(set(found))

def match_skills(candidate_skills, required_skills):
    candidate_set = set(candidate_skills)
    required_set = set(required_skills)

    matched = sorted(candidate_set.intersection(required_set))
    missing = sorted(required_set.difference(candidate_set))

    percentage = (
        len(matched) / len(required_set) * 100
        if required_set else 0
    )

    return {
        "matched": matched,
        "missing": missing,
        "percentage": round(percentage, 2)
    }

# Application interface
st.title("📄 AI Resume Screening & Job Matching System")

st.write(
    "Upload a candidate resume and compare it "
    "with the job requirements."
)

st.divider()

st.subheader("1. Upload Candidate Resume")

uploaded_file = st.file_uploader(
    "Upload Resume (PDF)",
    type=["pdf"]
)

st.subheader("2. Enter Job Description")

job_description = st.text_area(
    "Paste the job description here:",
    height=200,
    placeholder="Enter required skills..."
)

if st.button("Analyze Resume", type="primary"):

    if uploaded_file is None:
        st.error("Please upload a resume PDF.")

    elif not job_description.strip():
        st.error("Please enter a job description.")

    else:
        with st.spinner("Analyzing resume..."):

            resume_text = extract_resume_text(uploaded_file)

            if resume_text is None:
                st.error("Unable to read this PDF. Please try another PDF.")

            elif not resume_text:
                st.error(
                    "No readable text found in this PDF. "
                    "It may be a scanned image-based resume."
                )

            else:
                candidate_skills = extract_skills(resume_text)
                required_skills = extract_skills(job_description)

                result = match_skills(
                    candidate_skills,
                    required_skills
                )

                st.divider()
                st.subheader("3. Resume Matching Report")

                col1, col2, col3 = st.columns(3)

                col1.metric(
                    "Match Percentage",
                    f"{result['percentage']}%"
                )

                col2.metric(
                    "Matched Skills",
                    len(result["matched"])
                )

                col3.metric(
                    "Missing Skills",
                    len(result["missing"])
                )

                st.progress(result["percentage"] / 100)

                st.subheader("Matched Skills")

                if result["matched"]:
                    st.success(", ".join(result["matched"]))
                else:
                    st.info("No matching skills found.")

                st.subheader("Missing Skills")

                if result["missing"]:
                    st.warning(", ".join(result["missing"]))
                else:
                    st.success("All required skills matched!")

                st.subheader("Candidate Assessment")

                if result["percentage"] >= 75:
                    st.success("Strong skills match.")
                elif result["percentage"] >= 40:
                    st.info("Moderate skills match.")
                else:
                    st.warning("Low skills match.")

                st.write(
                    "The recruiter must review the candidate "
                    "before making the final hiring decision."
                )

                st.caption(
                    "This score is a screening aid, "
                    "not an automatic hiring decision."
                )

                with st.expander("View Detected Resume Skills"):
                    st.write(candidate_skills)

                with st.expander("View Extracted Resume Text"):
                    st.text(resume_text)
