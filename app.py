from flask import Flask, render_template, request

from analyzer.pdf_parser import extract_text_from_pdf
from analyzer.skill_extractor import extract_skills
from analyzer.resume_scorer import calculate_resume_score
from analyzer.job_matcher import extract_job_skills, calculate_job_match
from analyzer.ats_checker import check_ats_resume
from analyzer.recommendations import generate_recommendations

import os


app = Flask(__name__)


# ==========================================
# UPLOAD SETTINGS
# ==========================================

UPLOAD_FOLDER = "uploads"

app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

os.makedirs(UPLOAD_FOLDER, exist_ok=True)


# ==========================================
# HOME PAGE
# ==========================================

@app.route("/")
def home():

    return render_template("index.html")


# ==========================================
# RESUME ANALYZER
# ==========================================

@app.route("/analyze", methods=["POST"])
def analyze():

    # Check if resume was uploaded
    if "resume" not in request.files:
        return "No resume uploaded!"

    resume = request.files["resume"]

    # Check filename
    if resume.filename == "":
        return "Please select a resume!"

    # Only allow PDF
    if not resume.filename.lower().endswith(".pdf"):
        return "Please upload a PDF file!"

    # Save uploaded resume
    file_path = os.path.join(
        app.config["UPLOAD_FOLDER"],
        resume.filename
    )

    resume.save(file_path)

    # ==========================================
    # EXTRACT RESUME TEXT
    # ==========================================

    text = extract_text_from_pdf(file_path)

    if not text.strip():
        return "Could not extract text from this PDF. Please upload a text-based PDF."


    # ==========================================
    # EXTRACT SKILLS
    # ==========================================

    skills = extract_skills(text)


    # ==========================================
    # RESUME SCORE
    # ==========================================

    score, breakdown = calculate_resume_score(
        text,
        skills
    )


    # ==========================================
    # ATS SCORE
    # ==========================================

    ats_score, ats_results = check_ats_resume(text)


    # ==========================================
    # SHOW RESULTS
    # ==========================================

    return render_template(
        "result.html",

        # Resume analysis
        skills=skills,
        resume_text=text,
        score=score,
        breakdown=breakdown,

        # ATS analysis
        ats_score=ats_score,
        ats_results=ats_results
    )


# ==========================================
# JOB MATCH
# ==========================================

@app.route("/job-match", methods=["POST"])
def job_match():

    # ==========================================
    # GET JOB DESCRIPTION
    # ==========================================

    job_description = request.form.get(
        "job_description",
        ""
    )


    # Check job description
    if not job_description.strip():
        return "Please enter a job description!"


    # ==========================================
    # GET RESUME
    # ==========================================

    resume_file = request.files.get("resume")


    # Check resume
    if not resume_file or resume_file.filename == "":
        return "Please upload your resume!"


    # Only allow PDF
    if not resume_file.filename.lower().endswith(".pdf"):
        return "Please upload a PDF resume!"


    # ==========================================
    # SAVE RESUME
    # ==========================================

    file_path = os.path.join(
        app.config["UPLOAD_FOLDER"],
        resume_file.filename
    )

    resume_file.save(file_path)


    # ==========================================
    # EXTRACT RESUME TEXT
    # ==========================================

    resume_text = extract_text_from_pdf(
        file_path
    )


    if not resume_text.strip():
        return "Could not extract text from this PDF."


    # ==========================================
    # EXTRACT RESUME SKILLS
    # ==========================================

    resume_skills = extract_skills(
        resume_text
    )


    # ==========================================
    # EXTRACT JOB SKILLS
    # ==========================================

    job_skills = extract_job_skills(
        job_description
    )


    # ==========================================
    # CALCULATE JOB MATCH
    # ==========================================

    match_score, matched_skills, missing_skills, match_message = calculate_job_match(
        resume_skills,
        job_skills,
        job_description
    )


    # ==========================================
    # GENERATE RECOMMENDATIONS
    # ==========================================

    recommendations = generate_recommendations(
        match_score,
        matched_skills,
        missing_skills
    )


    # ==========================================
    # SHOW JOB MATCH RESULTS
    # ==========================================

    return render_template(
        "job_result.html",

        match_score=match_score,

        matched_skills=matched_skills,

        missing_skills=missing_skills,

        job_skills=job_skills,

        match_message=match_message,

        recommendations=recommendations
    )


# ==========================================
# RUN APPLICATION
# ==========================================

if __name__ == "__main__":

    app.run(debug=True)