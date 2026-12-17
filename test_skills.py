
from pdf_extractor import extract_resume_text
from skill_extractor import extract_skills


# Read sample resume
file_path = "sample_resume.pdf"

with open(file_path, "rb") as pdf:
    resume_text = extract_resume_text(pdf)


# Extract skills
skills = extract_skills(resume_text)


# Display results
print("\nRESUME SKILLS DETECTED:")
print("-----------------------")

for skill in skills:
    print(skill)

print("\nTotal skills found:", len(skills))
