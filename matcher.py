
def match_skills(candidate_skills, required_skills):

    candidate_set = set(candidate_skills)
    required_set = set(required_skills)

    matched_skills = list(
        candidate_set.intersection(required_set)
    )

    missing_skills = list(
        required_set.difference(candidate_set)
    )

    if len(required_set) == 0:
        match_percentage = 0
    else:
        match_percentage = (
            len(matched_skills) / len(required_set)
        ) * 100

    return {
        "matched_skills": sorted(matched_skills),
        "missing_skills": sorted(missing_skills),
        "match_percentage": round(match_percentage, 2)
    }