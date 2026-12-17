
import re


# List of technical skills
SKILLS = [
    "Python",
    "Java",
    "JavaScript",
    "C",
    "C++",
    "SQL",
    "HTML",
    "CSS",
    "React",
    "Node.js",
    "Streamlit",
    "Pandas",
    "NumPy",
    "Machine Learning",
    "Deep Learning",
    "NLP",
    "Natural Language Processing",
    "Data Science",
    "Data Analysis",
    "MySQL",
    "MongoDB",
    "AWS",
    "Azure",
    "Git",
    "GitHub",
    "Linux",
    "Docker",
    "Cybersecurity",
    "Flask",
    "Django"
]


def extract_skills(text):
    """
    Extract technical skills from resume or job description.
    """

    if not text:
        return []

    found_skills = []

    for skill in SKILLS:

        pattern = (
            r"(?<!\w)"
            + re.escape(skill)
            + r"(?!\w)"
        )

        if re.search(pattern, text, re.IGNORECASE):
            found_skills.append(skill)

    return found_skills
