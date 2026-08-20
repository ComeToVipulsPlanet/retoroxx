import re


# ============================================================
# UNIVERSAL SKILL DATABASE
# ============================================================

SKILLS = {

    # --------------------------------------------------------
    # PROGRAMMING & SOFTWARE
    # --------------------------------------------------------

    "Programming": [
        "Python",
        "Java",
        "C++",
        "C#",
        "C",
        "JavaScript",
        "TypeScript",
        "PHP",
        "Ruby",
        "Go",
        "Rust",
        "Kotlin",
        "Swift",
        "R",
        "MATLAB"
    ],

    "Web Development": [
        "HTML",
        "CSS",
        "React",
        "Angular",
        "Vue.js",
        "Node.js",
        "Express.js",
        "Django",
        "Flask",
        "Spring Boot",
        "REST API",
        "REST APIs",
        "Bootstrap",
        "Tailwind CSS"
    ],

    # --------------------------------------------------------
    # DATA & AI
    # --------------------------------------------------------

    "Data Analysis": [
        "SQL",
        "Excel",
        "Advanced Excel",
        "Pandas",
        "NumPy",
        "EDA",
        "Exploratory Data Analysis",
        "Data Cleaning",
        "Data Wrangling",
        "Data Normalization",
        "Data Analysis",
        "Quantitative Analysis",
        "Data Mining",
        "ETL"
    ],

    "Data Visualization": [
        "Power BI",
        "Tableau",
        "Dashboarding",
        "Dynamic Dashboarding",
        "Data Storytelling",
        "KPI Tracking",
        "Matplotlib",
        "Seaborn",
        "Plotly"
    ],

    "Machine Learning": [
        "Machine Learning",
        "Scikit-Learn",
        "Scikit-learn",
        "Predictive Modeling",
        "Supervised Learning",
        "Unsupervised Learning",
        "Regression",
        "Classification",
        "Deep Learning",
        "Neural Networks",
        "Natural Language Processing",
        "NLP",
        "Computer Vision",
        "TensorFlow",
        "PyTorch",
        "Keras"
    ],

    "Statistics": [
        "A/B Testing",
        "Descriptive Statistics",
        "Hypothesis Testing",
        "Statistical Analysis",
        "Probability",
        "Time Series Analysis"
    ],

    # --------------------------------------------------------
    # DATABASES & CLOUD
    # --------------------------------------------------------

    "Databases": [
        "MySQL",
        "PostgreSQL",
        "MongoDB",
        "SQLite",
        "Oracle",
        "Microsoft SQL Server",
        "Redis",
        "Firebase"
    ],

    "Cloud & DevOps": [
        "AWS",
        "Azure",
        "Google Cloud",
        "GCP",
        "Docker",
        "Kubernetes",
        "Jenkins",
        "CI/CD",
        "Linux",
        "Git",
        "GitHub",
        "GitLab"
    ],

    # --------------------------------------------------------
    # ENGINEERING
    # --------------------------------------------------------

    "Mechanical Engineering": [
        "AutoCAD",
        "SolidWorks",
        "CATIA",
        "ANSYS",
        "Creo",
        "Fusion 360",
        "CNC",
        "CAD",
        "CAM",
        "CAE",
        "3D Modeling",
        "Mechanical Design",
        "Thermodynamics",
        "Fluid Mechanics",
        "Manufacturing",
        "Machine Design",
        "Robotics",
        "Mechatronics"
    ],

    "Civil Engineering": [
        "AutoCAD",
        "Civil 3D",
        "STAAD Pro",
        "Revit",
        "Primavera",
        "MS Project",
        "Structural Analysis",
        "Structural Design",
        "Construction Management",
        "Quantity Surveying",
        "Surveying",
        "Concrete Technology",
        "Geotechnical Engineering",
        "Transportation Engineering"
    ],

    "Electrical Engineering": [
        "AutoCAD Electrical",
        "MATLAB",
        "Simulink",
        "PLC",
        "SCADA",
        "Arduino",
        "Embedded Systems",
        "Circuit Design",
        "Power Systems",
        "Electrical Design",
        "Control Systems",
        "Microcontrollers",
        "PCB Design",
        "VLSI"
    ],

    # --------------------------------------------------------
    # FINANCE & ACCOUNTING
    # --------------------------------------------------------

    "Finance & Accounting": [
        "Accounting",
        "Financial Analysis",
        "Financial Modeling",
        "Financial Reporting",
        "Budgeting",
        "Forecasting",
        "Auditing",
        "Taxation",
        "Bookkeeping",
        "Accounts Payable",
        "Accounts Receivable",
        "General Ledger",
        "GST",
        "Tally",
        "Tally ERP",
        "QuickBooks",
        "SAP",
        "Corporate Finance",
        "Investment Analysis"
    ],

    # --------------------------------------------------------
    # HUMAN RESOURCES
    # --------------------------------------------------------

    "Human Resources": [
        "Recruitment",
        "Talent Acquisition",
        "Human Resources",
        "HR",
        "Employee Relations",
        "Performance Management",
        "Payroll",
        "Onboarding",
        "Training and Development",
        "Learning and Development",
        "HR Analytics",
        "Workforce Planning",
        "Applicant Tracking System",
        "ATS"
    ],

    # --------------------------------------------------------
    # MARKETING & SALES
    # --------------------------------------------------------

    "Marketing": [
        "Digital Marketing",
        "SEO",
        "SEM",
        "Social Media Marketing",
        "Content Marketing",
        "Email Marketing",
        "Google Ads",
        "Google Analytics",
        "Market Research",
        "Brand Management",
        "Content Strategy",
        "Marketing Analytics",
        "Lead Generation"
    ],

    "Sales": [
        "Sales",
        "Business Development",
        "Lead Generation",
        "Customer Relationship Management",
        "CRM",
        "Salesforce",
        "Negotiation",
        "Account Management",
        "Client Management",
        "Cold Calling",
        "B2B Sales",
        "B2C Sales"
    ],

    # --------------------------------------------------------
    # DESIGN
    # --------------------------------------------------------

    "Design": [
        "Graphic Design",
        "UI Design",
        "UX Design",
        "UI/UX",
        "Figma",
        "Adobe Photoshop",
        "Adobe Illustrator",
        "Adobe XD",
        "Canva",
        "InDesign",
        "Wireframing",
        "Prototyping",
        "User Research",
        "Interaction Design"
    ],

    # --------------------------------------------------------
    # HEALTHCARE
    # --------------------------------------------------------

    "Healthcare": [
        "Patient Care",
        "Clinical Research",
        "Medical Coding",
        "Medical Billing",
        "Healthcare Management",
        "Nursing",
        "Pharmacy",
        "HIPAA",
        "Electronic Health Records",
        "EHR",
        "Medical Terminology"
    ],

    # --------------------------------------------------------
    # EDUCATION
    # --------------------------------------------------------

    "Education": [
        "Teaching",
        "Lesson Planning",
        "Curriculum Development",
        "Classroom Management",
        "Educational Technology",
        "Assessment",
        "Training",
        "Instructional Design",
        "Online Teaching",
        "E-learning"
    ],

    # --------------------------------------------------------
    # PROJECT & BUSINESS
    # --------------------------------------------------------

    "Project Management": [
        "Project Management",
        "Agile",
        "Scrum",
        "Kanban",
        "Jira",
        "Trello",
        "Project Planning",
        "Risk Management",
        "Stakeholder Management",
        "Resource Management",
        "Requirement Gathering",
        "Business Analysis",
        "Business Intelligence"
    ],

    # --------------------------------------------------------
    # SOFT SKILLS
    # --------------------------------------------------------

    "Soft Skills": [
        "Communication",
        "Leadership",
        "Teamwork",
        "Problem Solving",
        "Critical Thinking",
        "Time Management",
        "Adaptability",
        "Decision Making",
        "Presentation",
        "Public Speaking",
        "Collaboration"
    ]
}


# ============================================================
# SKILL EXTRACTION
# ============================================================

def extract_skills(text):

    if not text:
        return {}

    detected_skills = {}

    # Normalize text
    text_lower = text.lower()

    # Replace unusual whitespace
    text_lower = re.sub(r"\s+", " ", text_lower)

    for category, skills in SKILLS.items():

        found = []

        for skill in skills:

            skill_lower = skill.lower()

            # Escape special regex characters
            pattern = r"(?<!\w)" + re.escape(skill_lower) + r"(?!\w)"

            if re.search(pattern, text_lower):

                # Avoid duplicate skill names
                if skill not in found:
                    found.append(skill)

        if found:
            detected_skills[category] = found

    return detected_skills