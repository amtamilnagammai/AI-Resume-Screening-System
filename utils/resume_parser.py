import re


# Common technical skills for an AI & Data Science resume
SKILLS_LIST = [
    "Python",
    "Java",
    "C",
    "C++",
    "SQL",
    "HTML",
    "CSS",
    "JavaScript",
    "React",
    "Node.js",
    "Machine Learning",
    "Deep Learning",
    "Artificial Intelligence",
    "Data Science",
    "Data Analytics",
    "Natural Language Processing",
    "NLP",
    "Computer Vision",
    "Pandas",
    "NumPy",
    "Scikit-learn",
    "TensorFlow",
    "PyTorch",
    "Matplotlib",
    "Seaborn",
    "Plotly",
    "Streamlit",
    "Git",
    "GitHub",
    "MySQL",
    "MongoDB",
    "Database",
    "Data Structures",
    "Algorithms",
    "Computer Networks",
]


def extract_email(text):
    """Extract email address from resume text."""

    pattern = r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}"

    match = re.search(pattern, text)

    if match:
        return match.group(0)

    return "Not found"


def extract_phone(text):
    """Extract phone number from resume text."""

    pattern = r"(?:\+91[\s-]?)?[6-9]\d{9}"

    match = re.search(pattern, text)

    if match:
        return match.group(0)

    return "Not found"


def extract_name(text):
    """
    Extract a possible candidate name.

    This assumes the first non-empty line of the
    resume is usually the candidate's name.
    """

    lines = [
        line.strip()
        for line in text.splitlines()
        if line.strip()
    ]

    if not lines:
        return "Not found"

    # Ignore lines that look like contact information
    for line in lines[:5]:

        if "@" in line:
            continue

        if any(char.isdigit() for char in line):
            continue

        if len(line.split()) <= 6:
            return line

    return "Not found"


def extract_skills(text):
    """Find technical skills mentioned in the resume."""

    text_lower = text.lower()

    found_skills = []

    for skill in SKILLS_LIST:

        if skill.lower() in text_lower:
            found_skills.append(skill)

    return sorted(set(found_skills))


def extract_resume_information(text):
    """Extract important information from the resume."""

    information = {
        "name": extract_name(text),
        "email": extract_email(text),
        "phone": extract_phone(text),
        "skills": extract_skills(text),
    }

    return information

def calculate_resume_score(
    resume_skills,
    jobs_df,
    resume_text=""
):
    """
    Calculate an overall resume strength score.
    """

    # -----------------------------
    # 1. Skills Score
    # -----------------------------
    skill_count = len(resume_skills)

    if skill_count >= 10:
        skills_score = 100
    elif skill_count >= 7:
        skills_score = 85
    elif skill_count >= 5:
        skills_score = 70
    elif skill_count >= 3:
        skills_score = 55
    else:
        skills_score = 40

    # -----------------------------
    # 2. Education Score
    # -----------------------------
    education_keywords = [
        "bachelor",
        "b.tech",
        "btech",
        "degree",
        "master",
        "m.tech",
        "mtech",
        "engineering"
    ]

    text_lower = resume_text.lower()

    education_found = any(
        keyword in text_lower
        for keyword in education_keywords
    )

    education_score = 85 if education_found else 50

    # -----------------------------
    # 3. Certification Score
    # -----------------------------
    certification_keywords = [
        "certification",
        "certificate",
        "coursera",
        "great learning",
        "infosys",
        "simulation"
    ]

    certification_count = sum(
        keyword in text_lower
        for keyword in certification_keywords
    )

    if certification_count >= 4:
        certification_score = 90
    elif certification_count >= 2:
        certification_score = 75
    elif certification_count >= 1:
        certification_score = 60
    else:
        certification_score = 40

    # -----------------------------
    # 4. Job Compatibility Score
    # -----------------------------
    compatibility_score = 0

    if jobs_df is not None and len(jobs_df) > 0:

        from utils.job_matcher import rank_jobs

        ranked_jobs = rank_jobs(
            resume_skills,
            jobs_df
        )

        if ranked_jobs:
            compatibility_score = ranked_jobs[0]["match_score"]

    # -----------------------------
    # 5. Overall Score
    # -----------------------------
    overall_score = (
        skills_score * 0.30
        + education_score * 0.20
        + certification_score * 0.15
        + compatibility_score * 0.35
    )

    return {
        "overall_score": round(overall_score, 2),
        "skills_score": round(skills_score, 2),
        "education_score": round(education_score, 2),
        "certification_score": round(certification_score, 2),
        "compatibility_score": round(
            compatibility_score, 2
        )
    }