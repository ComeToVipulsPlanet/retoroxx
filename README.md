# 🤖 SkillForge AI — Resume Analyzer & Job Matcher

SkillForge AI is a Python + Flask web application that analyzes resumes,
evaluates ATS compatibility, extracts skills, calculates resume scores,
and compares resumes against job descriptions.

## 🚀 Features

- 📄 PDF Resume Upload
- 🧠 Automatic Resume Text Extraction
- 🔍 Skill Detection
- 📊 Resume Score Calculation
- 🤖 ATS Compatibility Checker
- 🎯 Job Description Matching
- 🟢 Matched Skills Detection
- 🔴 Missing Skills Detection
- 💡 Personalized Skill Recommendations
- 📈 Job Match Percentage
- 🌐 Flask Web Interface

## 🛠️ Technologies Used

- Python
- Flask
- HTML5
- CSS3
- Jinja2
- PDF Text Extraction
- Git & GitHub

## 📂 Project Structure

```text
SkillForge-AI/
│
├── analyzer/
│   ├── pdf_parser.py
│   ├── skill_extractor.py
│   ├── resume_scorer.py
│   ├── job_matcher.py
│   └── ats_checker.py
│
├── templates/
│   ├── index.html
│   ├── result.html
│   └── job_result.html
│
├── uploads/
├── app.py
├── requirements.txt
├── .gitignore
└── README.md