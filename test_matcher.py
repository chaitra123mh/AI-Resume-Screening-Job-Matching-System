
from matcher import match_skills

candidate_skills = [
    "Python",
    "Java",
    "SQL",
    "HTML",
    "CSS",
    "Machine Learning"
]

required_skills = [
    "Python",
    "SQL",
    "Machine Learning",
    "NLP",
    "Django",
    "AWS"
]

result = match_skills(
    candidate_skills,
    required_skills
)

print("\nRESUME MATCHING REPORT")
print("----------------------")

print("Matched Skills:", result["matched_skills"])

print("Missing Skills:", result["missing_skills"])

print("Match Percentage:",
      result["match_percentage"], "%")