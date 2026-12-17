from pdf_extractor import extract_resume_text

file_path = "sample_resume.pdf"

with open(file_path, "rb") as pdf:
    resume_text = extract_resume_text(pdf)

print("EXTRACTED RESUME TEXT:")
print(resume_text)