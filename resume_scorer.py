import re


def calculate_resume_score(text, skills):

    score = 0
    breakdown = {}

    text_lower = text.lower()

    # -------------------------
    # Contact Information
    # -------------------------

    contact_score = 0

    if re.search(r'[\w\.-]+@[\w\.-]+\.\w+', text):
        contact_score += 5

    if re.search(r'\+?\d[\d\s\-]{8,}', text):
        contact_score += 5

    breakdown["Contact Information"] = contact_score
    score += contact_score

    # -------------------------
    # Professional Summary
    # -------------------------

    summary_score = 10

    if "summary" not in text_lower and "objective" not in text_lower:
        summary_score = 0

    breakdown["Professional Summary"] = summary_score
    score += summary_score

    # -------------------------
    # Experience
    # -------------------------

    experience_score = 15

    if "experience" not in text_lower:
        experience_score = 0

    breakdown["Experience"] = experience_score
    score += experience_score

    # -------------------------
    # Education
    # -------------------------

    education_score = 10

    if "education" not in text_lower:
        education_score = 0

    breakdown["Education"] = education_score
    score += education_score

    # -------------------------
    # Projects
    # -------------------------

    project_score = 10

    if "project" not in text_lower:
        project_score = 0

    breakdown["Projects"] = project_score
    score += project_score

    # -------------------------
    # Skills
    # -------------------------

    total_skills = sum(len(skill_list) for skill_list in skills.values())

    if total_skills >= 15:
        skill_score = 30
    elif total_skills >= 10:
        skill_score = 25
    elif total_skills >= 6:
        skill_score = 20
    elif total_skills >= 3:
        skill_score = 15
    else:
        skill_score = 5

    breakdown["Skills"] = skill_score
    score += skill_score

    # -------------------------
    # Resume Length
    # -------------------------

    word_count = len(text.split())

    if word_count >= 400:
        length_score = 10
    elif word_count >= 250:
        length_score = 7
    elif word_count >= 150:
        length_score = 5
    else:
        length_score = 2

    breakdown["Resume Content"] = length_score
    score += length_score

    return score, breakdown