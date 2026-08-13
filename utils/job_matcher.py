import pandas as pd

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


# ============================================================
# LOAD JOBS
# ============================================================

def load_jobs(file_path="data/jobs.csv"):
    """
    Load job data from CSV.
    """
    return pd.read_csv(file_path)


# ============================================================
# NORMALIZE SKILLS
# ============================================================

def normalize_skill(skill):
    """
    Normalize skill names for comparison.
    """

    skill = str(skill).lower().strip()

    replacements = {
        "scikit learn": "scikit-learn",
        "scikitlearn": "scikit-learn",
        "database systems": "database"
    }

    return replacements.get(
        skill,
        skill
    )


# ============================================================
# CALCULATE SKILL MATCH SCORE
# ============================================================

def calculate_match_score(
    resume_skills,
    required_skills
):
    """
    Calculate percentage match between
    resume skills and required job skills.
    """

    resume_set = {
        normalize_skill(skill)
        for skill in resume_skills
    }

    required_set = {
        normalize_skill(skill)
        for skill in required_skills
    }

    if not required_set:
        return 0

    matching_skills = resume_set.intersection(
        required_set
    )

    score = (
        len(matching_skills)
        / len(required_set)
    ) * 100

    return round(score, 2)


# ============================================================
# FIND MATCHING SKILLS
# ============================================================

def find_matching_skills(
    resume_skills,
    required_skills
):
    """
    Return skills available in both
    resume and job requirements.
    """

    resume_set = {
        normalize_skill(skill)
        for skill in resume_skills
    }

    required_set = {
        normalize_skill(skill)
        for skill in required_skills
    }

    return sorted(
        resume_set.intersection(
            required_set
        )
    )


# ============================================================
# FIND MISSING SKILLS
# ============================================================

def find_missing_skills(
    resume_skills,
    required_skills
):
    """
    Return job skills missing from resume.
    """

    resume_set = {
        normalize_skill(skill)
        for skill in resume_skills
    }

    required_set = {
        normalize_skill(skill)
        for skill in required_skills
    }

    return sorted(
        required_set - resume_set
    )


# ============================================================
# TF-IDF TEXT SIMILARITY
# ============================================================

def calculate_text_similarity(
    resume_text,
    job_text
):
    """
    Calculate similarity between resume text
    and job text using TF-IDF and cosine similarity.

    Returns a percentage from 0 to 100.
    """

    resume_text = str(
        resume_text
    ).lower()

    job_text = str(
        job_text
    ).lower()

    if not resume_text.strip():
        return 0.0

    if not job_text.strip():
        return 0.0

    documents = [
        resume_text,
        job_text
    ]

    vectorizer = TfidfVectorizer(
        stop_words="english"
    )

    try:

        tfidf_matrix = (
            vectorizer.fit_transform(
                documents
            )
        )

        similarity = cosine_similarity(
            tfidf_matrix[0:1],
            tfidf_matrix[1:2]
        )[0][0]

        return round(
            float(similarity * 100),
            2
        )

    except ValueError:

        return 0.0


# ============================================================
# COMBINED AI MATCH SCORE
# ============================================================

def calculate_ai_match_score(
    skill_score,
    text_score
):
    """
    Combine skill matching and TF-IDF similarity.

    Skill matching = 70%
    Text similarity = 30%
    """

    final_score = (
        skill_score * 0.70
        + text_score * 0.30
    )

    return round(
        final_score,
        2
    )


# ============================================================
# RANK JOBS
# ============================================================

def rank_jobs(
    resume_skills,
    jobs_df,
    resume_text=""
):
    """
    Rank jobs using:

    1. Skill matching
    2. TF-IDF text similarity
    3. Combined AI score

    Returns a list of dictionaries.
    """

    results = []

    for _, job in jobs_df.iterrows():

        # ----------------------------------------------------
        # REQUIRED SKILLS
        # ----------------------------------------------------

        required_skills = [
            skill.strip()
            for skill in str(
                job["required_skills"]
            ).split(",")
            if skill.strip()
        ]

        # ----------------------------------------------------
        # SKILL MATCH SCORE
        # ----------------------------------------------------

        skill_score = calculate_match_score(
            resume_skills,
            required_skills
        )

        # ----------------------------------------------------
        # MATCHING SKILLS
        # ----------------------------------------------------

        matching_skills = find_matching_skills(
            resume_skills,
            required_skills
        )

        # ----------------------------------------------------
        # MISSING SKILLS
        # ----------------------------------------------------

        missing_skills = find_missing_skills(
            resume_skills,
            required_skills
        )

        # ----------------------------------------------------
        # CREATE JOB TEXT
        # ----------------------------------------------------

        job_text = (
            str(job["job_title"])
            + " "
            + str(job["description"])
            + " "
            + str(job["required_skills"])
        )

        # ----------------------------------------------------
        # TF-IDF SCORE
        # ----------------------------------------------------

        text_score = calculate_text_similarity(
            resume_text,
            job_text
        )

        # ----------------------------------------------------
        # FINAL AI SCORE
        # ----------------------------------------------------

        if str(resume_text).strip():

            final_score = calculate_ai_match_score(
                skill_score,
                text_score
            )

        else:

            final_score = skill_score

        # ----------------------------------------------------
        # STORE RESULT
        # ----------------------------------------------------

        results.append({

            "job_id":
                job["job_id"],

            "job_title":
                job["job_title"],

            "company":
                job["company"],

            "description":
                job["description"],

            "match_score":
                final_score,

            "skill_score":
                skill_score,

            "text_similarity":
                text_score,

            "matching_skills":
                matching_skills,

            "missing_skills":
                missing_skills
        })

    # --------------------------------------------------------
    # SORT BY FINAL AI SCORE
    # --------------------------------------------------------

    results.sort(
        key=lambda x: x["match_score"],
        reverse=True
    )

    return results


# ============================================================
# CALCULATE JOB MATCHES
# ============================================================

def calculate_job_matches(
    resume_text,
    jobs_df
):
    """
    Calculate job matches directly from resume text.

    This function is kept for compatibility with
    the project's existing tests.

    Returns:
        pandas.DataFrame
    """

    resume_text = str(
        resume_text
    ).lower()

    detected_skills = set()

    # --------------------------------------------------------
    # COLLECT ALL SKILLS FROM JOB DATA
    # --------------------------------------------------------

    all_skills = set()

    for _, job in jobs_df.iterrows():

        required_skills = str(
            job["required_skills"]
        ).split(",")

        for skill in required_skills:

            skill = skill.strip()

            if skill:
                all_skills.add(skill)

    # --------------------------------------------------------
    # DETECT SKILLS IN RESUME
    # --------------------------------------------------------

    for skill in all_skills:

        skill_lower = skill.lower().strip()

        if skill_lower in resume_text:

            detected_skills.add(skill)

    # --------------------------------------------------------
    # RANK JOBS
    # --------------------------------------------------------

    ranked_results = rank_jobs(
        list(detected_skills),
        jobs_df,
        resume_text
    )

    # --------------------------------------------------------
    # RETURN DATAFRAME
    # --------------------------------------------------------

    return pd.DataFrame(
        ranked_results
    )