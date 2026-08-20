from analyzer.skill_extractor import SKILLS
import re


def normalize_text(text):
    """
    Normalize text for better skill matching.
    """
    text = text.lower()

    # Replace common separators with spaces
    text = re.sub(r"[/|,;()\[\]{}]", " ", text)

    # Remove extra spaces
    text = re.sub(r"\s+", " ", text)

    return text.strip()


def extract_job_skills(job_description):

    job_text = normalize_text(job_description)

    required_skills = []

    for category, skill_list in SKILLS.items():

        for skill in skill_list:

            skill_normalized = normalize_text(skill)

            # Word/phrase based matching
            pattern = r"\b" + re.escape(skill_normalized) + r"\b"

            if re.search(pattern, job_text):

                required_skills.append(skill)

    # Remove duplicates while keeping order
    return list(dict.fromkeys(required_skills))


def calculate_job_match(
    resume_skills,
    job_skills,
    job_description
):

    # ==========================================
    # VALIDATE JOB DESCRIPTION
    # ==========================================

    word_count = len(job_description.split())

    if word_count < 5:

        return (
            None,
            [],
            [],
            "The job description is too short. "
            "Please provide more details about skills, "
            "responsibilities, or qualifications."
        )


    # ==========================================
    # NO SKILLS FOUND
    # ==========================================

    if not job_skills:

        return (
            None,
            [],
            [],
            "No recognized skills were found in the job description. "
            "Try adding specific technologies, tools, programming "
            "languages, or technical requirements."
        )


    # ==========================================
    # GET RESUME SKILLS
    # ==========================================

    resume_skill_list = []

    for skill_list in resume_skills.values():

        resume_skill_list.extend(skill_list)


    # Normalize resume skills
    resume_skill_normalized = set(
        normalize_text(skill)
        for skill in resume_skill_list
    )


    # ==========================================
    # COMPARE SKILLS
    # ==========================================

    matched_skills = []
    missing_skills = []

    for skill in job_skills:

        normalized_skill = normalize_text(skill)

        if normalized_skill in resume_skill_normalized:

            matched_skills.append(skill)

        else:

            missing_skills.append(skill)


    # ==========================================
    # CALCULATE SCORE
    # ==========================================

    total_skills = len(job_skills)

    matched_count = len(matched_skills)

    match_score = round(
        (matched_count / total_skills) * 100
    )


    # ==========================================
    # MATCH MESSAGE
    # ==========================================

    if match_score >= 80:

        message = (
            "Excellent match! Your resume strongly matches "
            "the skills required for this position."
        )

    elif match_score >= 60:

        message = (
            "Good match! Your resume matches many of the "
            "important skills, but adding a few missing skills "
            "could strengthen your application."
        )

    elif match_score >= 40:

        message = (
            "Moderate match. You have some relevant skills, "
            "but there are several areas that could be improved."
        )

    else:

        message = (
            "Low match. Consider developing the missing skills "
            "and adding relevant projects to your resume."
        )


    # ==========================================
    # RETURN RESULTS
    # ==========================================

    return (
        match_score,
        matched_skills,
        missing_skills,
        message
    )