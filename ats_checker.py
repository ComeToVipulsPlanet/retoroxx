import re


def check_ats_resume(text):

    text_lower = text.lower()

    results = {}

    score = 0

    # ==========================================
    # CONTACT INFORMATION
    # ==========================================

    email_found = bool(
        re.search(
            r'[\w\.-]+@[\w\.-]+\.\w+',
            text
        )
    )

    phone_found = bool(
        re.search(
            r'(\+91[\s-]?)?[6-9]\d{9}',
            text
        )
    )

    if email_found:
        score += 10

    if phone_found:
        score += 5

    results["Contact Information"] = {
        "status": email_found and phone_found,
        "message": (
            "Email and phone number detected."
            if email_found and phone_found
            else "Add a professional email and phone number."
        )
    }


    # ==========================================
    # PROFESSIONAL SUMMARY
    # ==========================================

    summary_keywords = [
        "summary",
        "professional summary",
        "profile",
        "objective"
    ]

    summary_found = any(
        keyword in text_lower
        for keyword in summary_keywords
    )

    if summary_found:
        score += 10

    results["Professional Summary"] = {
        "status": summary_found,
        "message": (
            "Professional summary detected."
            if summary_found
            else "Add a professional summary."
        )
    }


    # ==========================================
    # SKILLS
    # ==========================================

    skills_found = any(
        keyword in text_lower
        for keyword in [
            "skills",
            "technical skills",
            "core skills",
            "competencies"
        ]
    )

    if skills_found:
        score += 15

    results["Skills Section"] = {
        "status": skills_found,
        "message": (
            "Skills section detected."
            if skills_found
            else "Add a dedicated skills section."
        )
    }


    # ==========================================
    # EXPERIENCE
    # ==========================================

    experience_found = any(
        keyword in text_lower
        for keyword in [
            "experience",
            "work experience",
            "professional experience",
            "employment"
        ]
    )

    if experience_found:
        score += 15

    results["Experience Section"] = {
        "status": experience_found,
        "message": (
            "Experience section detected."
            if experience_found
            else "Add a professional experience section."
        )
    }


    # ==========================================
    # EDUCATION
    # ==========================================

    education_found = any(
        keyword in text_lower
        for keyword in [
            "education",
            "bachelor",
            "master",
            "university",
            "college",
            "degree"
        ]
    )

    if education_found:
        score += 10

    results["Education Section"] = {
        "status": education_found,
        "message": (
            "Education information detected."
            if education_found
            else "Add your education details."
        )
    }


    # ==========================================
    # PROJECTS
    # ==========================================

    projects_found = any(
        keyword in text_lower
        for keyword in [
            "projects",
            "project experience",
            "personal projects"
        ]
    )

    if projects_found:
        score += 10

    results["Projects Section"] = {
        "status": projects_found,
        "message": (
            "Projects section detected."
            if projects_found
            else "Add relevant projects."
        )
    }


    # ==========================================
    # ACTION WORDS
    # ==========================================

    action_words = [
        "developed",
        "created",
        "designed",
        "implemented",
        "analyzed",
        "built",
        "managed",
        "improved",
        "automated",
        "optimized"
    ]

    action_word_count = sum(
        text_lower.count(word)
        for word in action_words
    )

    if action_word_count >= 3:
        score += 10

    results["Action Words"] = {
        "status": action_word_count >= 3,
        "message": (
            "Good use of action-oriented language."
            if action_word_count >= 3
            else "Use more action words such as developed, analyzed, built, and implemented."
        )
    }


    # ==========================================
    # MEASURABLE ACHIEVEMENTS
    # ==========================================

    numbers_found = re.findall(
        r'\b\d+%|\b\d+\+|\b\d+\s*(?:years?|months?|hours?)\b',
        text_lower
    )

    measurable = len(numbers_found) >= 2

    if measurable:
        score += 10

    results["Measurable Achievements"] = {
        "status": measurable,
        "message": (
            "Resume contains measurable achievements."
            if measurable
            else "Add numbers, percentages, or measurable results to your achievements."
        )
    }


    # ==========================================
    # RETURN RESULTS
    # ==========================================

    return score, results