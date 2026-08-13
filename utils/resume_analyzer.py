# ============================================================
# AI RESUME ANALYZER
# ============================================================


def analyze_resume(
    resume_text,
    resume_info,
    best_match_score,
    best_job=None
):
    """
    Analyze a resume and generate:
    - strengths
    - improvement suggestions
    - skill gaps
    - learning recommendations
    - project recommendations
    """

    text_lower = resume_text.lower()

    skills = resume_info.get("skills", [])

    strengths = []
    suggestions = []

    # ========================================================
    # SKILL ANALYSIS
    # ========================================================

    if len(skills) >= 8:
        strengths.append(
            "Excellent technical skill coverage"
        )

    elif len(skills) >= 6:
        strengths.append(
            "Good technical skill coverage"
        )

    elif len(skills) >= 4:
        strengths.append(
            "Moderate technical skill coverage"
        )

        suggestions.append(
            "Add more relevant technical skills"
        )

    else:
        suggestions.append(
            "Improve your technical skill section"
        )

    # ========================================================
    # PROJECT ANALYSIS
    # ========================================================

    project_keywords = [
        "project",
        "projects",
        "developed",
        "built",
        "implemented",
        "application",
        "system"
    ]

    project_found = any(
        word in text_lower
        for word in project_keywords
    )

    if project_found:
        strengths.append(
            "Projects are mentioned in the resume"
        )

    else:
        suggestions.append(
            "Add 2-3 technical projects with "
            "clear descriptions and technologies used"
        )

    # ========================================================
    # CERTIFICATION ANALYSIS
    # ========================================================

    certification_keywords = [
        "certification",
        "certifications",
        "certificate",
        "certified",
        "coursera",
        "udemy",
        "nptel",
        "great learning",
        "infosys",
        "deloitte"
    ]

    certification_found = any(
        word in text_lower
        for word in certification_keywords
    )

    if certification_found:
        strengths.append(
            "Certifications are present"
        )

    else:
        suggestions.append(
            "Consider adding relevant certifications"
        )

    # ========================================================
    # EDUCATION ANALYSIS
    # ========================================================

    education_keywords = [
        "education",
        "bachelor",
        "b.tech",
        "btech",
        "b.e",
        "be ",
        "master",
        "degree",
        "university",
        "college",
        "engineering"
    ]

    education_found = any(
        word in text_lower
        for word in education_keywords
    )

    if education_found:
        strengths.append(
            "Education information is available"
        )

    else:
        suggestions.append(
            "Add complete education details"
        )

    # ========================================================
    # JOB COMPATIBILITY
    # ========================================================

    if best_match_score >= 80:

        strengths.append(
            "Strong compatibility with available jobs"
        )

    elif best_match_score >= 60:

        suggestions.append(
            "Improve skills related to your target jobs"
        )

    else:

        suggestions.append(
            "Develop more job-specific technical skills"
        )

    # ========================================================
    # SKILL GAP ANALYSIS
    # ========================================================

    missing_skills = []

    if best_job is not None:

        missing_skills = best_job.get(
            "missing_skills",
            []
        )

    # ========================================================
    # LEARNING RECOMMENDATIONS
    # ========================================================

    learning_map = {

        "python":
            "Practice Python programming, OOP, "
            "functions, modules and APIs.",

        "sql":
            "Learn SQL queries, joins, subqueries, "
            "aggregation and database design.",

        "pandas":
            "Learn Pandas for data cleaning, "
            "data manipulation and analysis.",

        "numpy":
            "Learn NumPy arrays, mathematical "
            "operations and numerical computing.",

        "scikit-learn":
            "Learn machine learning algorithms, "
            "model training, evaluation and pipelines.",

        "machine learning":
            "Study supervised and unsupervised "
            "machine learning algorithms.",

        "artificial intelligence":
            "Learn AI fundamentals and practical "
            "AI application development.",

        "nlp":
            "Learn Natural Language Processing, "
            "text preprocessing, classification "
            "and text representation.",

        "data science":
            "Practice data analysis, visualization, "
            "statistics and predictive modelling.",

        "data analytics":
            "Learn data cleaning, visualization, "
            "statistics and business analytics.",

        "database":
            "Learn database design, SQL, "
            "normalization and CRUD operations.",

        "git":
            "Learn Git version control, branching, "
            "commits and GitHub workflows.",

        "excel":
            "Improve Excel skills including formulas, "
            "pivot tables and data visualization."
    }

    learning_recommendations = []

    for skill in missing_skills:

        skill_lower = skill.lower().strip()

        recommendation = learning_map.get(
            skill_lower,
            f"Learn the fundamentals of {skill} "
            "and build a small practical project."
        )

        learning_recommendations.append({
            "skill": skill,
            "recommendation": recommendation
        })

    # ========================================================
    # PROJECT RECOMMENDATIONS
    # ========================================================

    project_recommendations = []

    missing_lower = [
        skill.lower().strip()
        for skill in missing_skills
    ]

    if "nlp" in missing_lower:

        project_recommendations.append(
            "AI Resume Skill Extraction using NLP"
        )

    if (
        "machine learning" in missing_lower
        or "scikit-learn" in missing_lower
    ):

        project_recommendations.append(
            "Machine Learning Based Student "
            "Performance Prediction"
        )

    if (
        "pandas" in missing_lower
        or "numpy" in missing_lower
    ):

        project_recommendations.append(
            "Exploratory Data Analysis Dashboard"
        )

    if (
        "sql" in missing_lower
        or "database" in missing_lower
    ):

        project_recommendations.append(
            "Student Placement Management System"
        )

    if (
        "data science" in missing_lower
        or "data analytics" in missing_lower
    ):

        project_recommendations.append(
            "Data Analytics and Business "
            "Intelligence Dashboard"
        )

    if not project_recommendations:

        project_recommendations.append(
            "Build an end-to-end AI/ML project "
            "using your strongest technical skills."
        )

    # ========================================================
    # RETURN ANALYSIS
    # ========================================================

    return {

        "strengths": strengths,

        "suggestions": suggestions,

        "missing_skills": missing_skills,

        "learning_recommendations":
            learning_recommendations,

        "project_recommendations":
            project_recommendations
    }