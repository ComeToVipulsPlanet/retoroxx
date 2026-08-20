def generate_recommendations(
    match_score,
    matched_skills,
    missing_skills
):

    recommendations = []


    # ==========================================
    # MATCH SCORE RECOMMENDATION
    # ==========================================

    if match_score >= 80:

        recommendations.append(
            "Excellent match! Your resume strongly "
            "matches the requirements of this job."
        )

    elif match_score >= 60:

        recommendations.append(
            "Good match! Your profile matches many "
            "of the important job requirements."
        )

    elif match_score >= 40:

        recommendations.append(
            "Moderate match. Improving your missing "
            "skills could significantly increase your score."
        )

    else:

        recommendations.append(
            "Low match. Focus on developing the required "
            "skills before applying."
        )


    # ==========================================
    # MISSING SKILLS
    # ==========================================

    if missing_skills:

        top_missing = missing_skills[:5]

        skills_text = ", ".join(top_missing)

        recommendations.append(
            f"Priority skills to improve: {skills_text}."
        )


        # Individual recommendations

        for skill in top_missing:

            recommendations.append(
                f"Consider learning or building a project "
                f"using {skill}."
            )


    # ==========================================
    # MATCHED SKILLS
    # ==========================================

    if matched_skills:

        recommendations.append(
            f"Your resume already contains "
            f"{len(matched_skills)} skills relevant to this job."
        )


    # ==========================================
    # RESUME TIP
    # ==========================================

    recommendations.append(
        "Highlight your strongest matching skills "
        "near the top of your resume."
    )


    # ==========================================
    # PROJECT TIP
    # ==========================================

    if missing_skills:

        recommendations.append(
            "Build practical projects using the missing "
            "skills and add measurable results to your resume."
        )

    else:

        recommendations.append(
            "Consider adding more measurable achievements "
            "to make your resume stronger."
        )


    return recommendations