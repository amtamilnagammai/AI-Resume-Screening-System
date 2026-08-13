import streamlit as st
import pandas as pd
import plotly.express as px

from utils.pdf_parser import extract_text_from_pdf
from utils.resume_parser import extract_resume_information

from utils.job_matcher import (
    load_jobs,
    rank_jobs,
    find_matching_skills,
    find_missing_skills,
    calculate_match_score
)

from utils.resume_analyzer import analyze_resume


# ============================================================
# PAGE CONFIGURATION
# ============================================================

st.set_page_config(
    page_title="AI Resume Screening System",
    page_icon="📄",
    layout="wide"
)


# ============================================================
# HELPER FUNCTIONS
# ============================================================

def calculate_resume_strength(
    resume_text,
    resume_info,
    best_match_score
):
    """
    Calculate overall resume strength.

    Components:
    Skills              = 35%
    Education           = 20%
    Certifications      = 15%
    Job Compatibility   = 30%
    """

    text_lower = str(resume_text).lower()

    # --------------------------------------------------------
    # SKILLS
    # --------------------------------------------------------

    skills = resume_info.get(
        "skills",
        []
    )

    skill_count = len(skills)

    if skill_count >= 10:
        skills_score = 100

    elif skill_count >= 8:
        skills_score = 95

    elif skill_count >= 7:
        skills_score = 85

    elif skill_count >= 5:
        skills_score = 75

    elif skill_count >= 3:
        skills_score = 60

    elif skill_count >= 1:
        skills_score = 40

    else:
        skills_score = 0

    # --------------------------------------------------------
    # EDUCATION
    # --------------------------------------------------------

    education_keywords = [
        "education",
        "bachelor",
        "b.tech",
        "btech",
        "b.e",
        "be ",
        "m.tech",
        "mtech",
        "m.e",
        "me ",
        "master",
        "degree",
        "university",
        "college",
        "engineering",
        "computer science",
        "information technology"
    ]

    education_found = any(
        keyword in text_lower
        for keyword in education_keywords
    )

    education_score = (
        85
        if education_found
        else 40
    )

    # --------------------------------------------------------
    # CERTIFICATIONS
    # --------------------------------------------------------

    certification_keywords = [
        "certification",
        "certifications",
        "certified",
        "certificate",
        "course",
        "coursera",
        "udemy",
        "nptel",
        "google certificate",
        "ibm certificate",
        "microsoft certificate",
        "infosys",
        "deloitte",
        "great learning"
    ]

    certification_found = any(
        keyword in text_lower
        for keyword in certification_keywords
    )

    certifications_score = (
        90
        if certification_found
        else 40
    )

    # --------------------------------------------------------
    # JOB COMPATIBILITY
    # --------------------------------------------------------

    compatibility_score = float(
        best_match_score
    )

    # --------------------------------------------------------
    # OVERALL
    # --------------------------------------------------------

    overall_score = (
        skills_score * 0.35
        + education_score * 0.20
        + certifications_score * 0.15
        + compatibility_score * 0.30
    )

    return {
        "overall": round(
            overall_score,
            2
        ),
        "skills": skills_score,
        "education": education_score,
        "certifications": certifications_score,
        "job_compatibility": compatibility_score
    }


def get_resume_strength_message(score):

    if score >= 90:

        return (
            "Excellent resume strength! 🌟 "
            "Your profile is highly competitive."
        )

    elif score >= 80:

        return (
            "Good resume strength! 👍 "
            "A few improvements can make your "
            "profile stronger."
        )

    elif score >= 70:

        return (
            "Good foundation! 💪 "
            "Adding more relevant skills and "
            "certifications can improve your profile."
        )

    elif score >= 60:

        return (
            "Average resume strength. 📈 "
            "Focus on improving your technical "
            "skills and qualifications."
        )

    else:

        return (
            "Your resume needs improvement. 📚 "
            "Focus on skills, education, "
            "certifications and relevant projects."
        )


# ============================================================
# TITLE
# ============================================================

st.title(
    "📄 AI Resume Screening & Job Recommendation System"
)

st.write(
    "An AI & Data Science project for analyzing resumes "
    "and recommending suitable job opportunities."
)


# ============================================================
# SIDEBAR
# ============================================================

st.sidebar.title(
    "Navigation"
)

page = st.sidebar.selectbox(
    "Select a page",
    [
        "Home",
        "Dashboard",
        "Resume Analysis",
        "Job Recommendations",
        "Skill Gap Analysis",
        "AI Resume Improvement"
    ]
)


# ============================================================
# HOME
# ============================================================

if page == "Home":

    st.header(
        "Welcome 👋"
    )

    st.write(
        """
        This system analyzes a candidate's resume using
        Natural Language Processing and Machine Learning.
        """
    )

    st.subheader(
        "The system will:"
    )

    st.markdown(
        """
        - 📄 Read resume PDF files
        - 🔍 Extract important information
        - 🧠 Analyze resume skills
        - 🎯 Match resumes with job descriptions
        - 🤖 Use TF-IDF NLP similarity
        - 📊 Calculate job matching scores
        - 💼 Recommend suitable jobs
        - 📚 Identify missing skills
        - 📈 Provide skill-gap analysis
        - ⭐ Calculate resume strength score
        - 🤖 Provide resume improvement suggestions
        - 📊 Display an AI resume intelligence dashboard
        """
    )

    st.success(
        "Application is running successfully! ✅"
    )


# ============================================================
# DASHBOARD
# ============================================================

elif page == "Dashboard":

    st.header(
        "📊 AI Resume Intelligence Dashboard"
    )

    st.write(
        "Analyze your resume, explore job matches, "
        "and identify skills you should improve."
    )

    uploaded_file = st.file_uploader(
        "Upload your resume",
        type=["pdf"],
        key="dashboard_resume"
    )

    if uploaded_file is not None:

        try:

            # ------------------------------------------------
            # EXTRACT PDF
            # ------------------------------------------------

            resume_text = extract_text_from_pdf(
                uploaded_file
            )

            if not resume_text:

                st.warning(
                    "Could not extract text from "
                    "the uploaded resume."
                )

            else:

                # ------------------------------------------------
                # RESUME INFORMATION
                # ------------------------------------------------

                resume_info = (
                    extract_resume_information(
                        resume_text
                    )
                )

                resume_skills = resume_info.get(
                    "skills",
                    []
                )

                # ------------------------------------------------
                # LOAD JOBS
                # ------------------------------------------------

                jobs = load_jobs(
                    "data/jobs.csv"
                )

                # ------------------------------------------------
                # AI JOB RANKING
                # ------------------------------------------------

                results = rank_jobs(
                    resume_skills,
                    jobs,
                    resume_text
                )

                results_df = pd.DataFrame(
                    results
                )

                st.success(
                    "Resume analyzed successfully! ✅"
                )

                # =================================================
                # RESUME OVERVIEW
                # =================================================

                st.subheader(
                    "📌 Resume Overview"
                )

                col1, col2, col3, col4 = (
                    st.columns(4)
                )

                with col1:

                    st.metric(
                        "📄 Resume",
                        "Uploaded"
                    )

                with col2:

                    st.metric(
                        "💼 Available Jobs",
                        len(jobs)
                    )

                with col3:

                    st.metric(
                        "🧠 Skills Detected",
                        len(resume_skills)
                    )

                with col4:

                    best_score = (
                        float(
                            results[0][
                                "match_score"
                            ]
                        )
                        if results
                        else 0
                    )

                    st.metric(
                        "🎯 Best Match",
                        f"{best_score:.1f}%"
                    )

                st.divider()

                # =================================================
                # AI MATCHING
                # =================================================

                if results:

                    best_job = results[0]

                    st.subheader(
                        "🤖 AI Job Matching Analysis"
                    )

                    ai_col1, ai_col2, ai_col3 = (
                        st.columns(3)
                    )

                    with ai_col1:

                        st.metric(
                            "🧠 Skill Match",
                            f"{best_job['skill_score']}%"
                        )

                    with ai_col2:

                        st.metric(
                            "🔍 NLP Similarity",
                            f"{best_job['text_similarity']}%"
                        )

                    with ai_col3:

                        st.metric(
                            "🎯 Final AI Score",
                            f"{best_job['match_score']}%"
                        )

                    st.write(
                        "Final AI score = 70% Skill Match "
                        "+ 30% TF-IDF NLP Similarity."
                    )

                    st.progress(
                        int(
                            min(
                                float(
                                    best_job[
                                        "match_score"
                                    ]
                                ),
                                100
                            )
                        )
                    )

                st.divider()

                # =================================================
                # RESUME STRENGTH
                # =================================================

                st.subheader(
                    "⭐ Resume Strength Score"
                )

                st.write(
                    "An overall score based on your "
                    "skills, education, certifications "
                    "and job compatibility."
                )

                strength = calculate_resume_strength(
                    resume_text,
                    resume_info,
                    best_score
                )

                overall_score = strength[
                    "overall"
                ]

                score_col1, score_col2 = (
                    st.columns([1, 3])
                )

                with score_col1:

                    st.metric(
                        "⭐ Overall Resume Score",
                        f"{overall_score}/100"
                    )

                with score_col2:

                    st.progress(
                        int(
                            min(
                                overall_score,
                                100
                            )
                        )
                    )

                st.write(
                    f"**Resume Strength:** "
                    f"{overall_score}/100"
                )

                breakdown1, breakdown2, breakdown3, breakdown4 = (
                    st.columns(4)
                )

                with breakdown1:

                    st.metric(
                        "🧠 Skills",
                        f"{strength['skills']}%"
                    )

                with breakdown2:

                    st.metric(
                        "🎓 Education",
                        f"{strength['education']}%"
                    )

                with breakdown3:

                    st.metric(
                        "📜 Certifications",
                        f"{strength['certifications']}%"
                    )

                with breakdown4:

                    st.metric(
                        "🎯 Job Compatibility",
                        f"{strength['job_compatibility']:.1f}%"
                    )

                message = get_resume_strength_message(
                    overall_score
                )

                if overall_score >= 80:

                    st.success(
                        f"👍 {message}"
                    )

                elif overall_score >= 60:

                    st.warning(
                        f"💡 {message}"
                    )

                else:

                    st.error(
                        f"⚠️ {message}"
                    )

                st.divider()

                # =================================================
                # CANDIDATE
                # =================================================

                st.subheader(
                    "👤 Candidate Information"
                )

                candidate_col1, candidate_col2, candidate_col3 = (
                    st.columns(3)
                )

                with candidate_col1:

                    st.write(
                        "**Name**"
                    )

                    st.info(
                        resume_info.get(
                            "name",
                            "Not detected"
                        )
                    )

                with candidate_col2:

                    st.write(
                        "**Email**"
                    )

                    st.info(
                        resume_info.get(
                            "email",
                            "Not detected"
                        )
                    )

                with candidate_col3:

                    st.write(
                        "**Phone**"
                    )

                    st.info(
                        resume_info.get(
                            "phone",
                            "Not detected"
                        )
                    )

                st.divider()

                # =================================================
                # BEST JOB
                # =================================================

                if results:

                    st.subheader(
                        "🏆 Best Job Recommendation"
                    )

                    best_job = results[0]

                    st.success(
                        f"💼 **{best_job['job_title']}** "
                        f"at **{best_job['company']}**"
                    )

                    st.write(
                        f"**Match Score:** "
                        f"{best_job['match_score']}%"
                    )

                    st.progress(
                        int(
                            min(
                                float(
                                    best_job[
                                        "match_score"
                                    ]
                                ),
                                100
                            )
                        )
                    )

                    st.write(
                        "**Matching Skills:**"
                    )

                    if best_job[
                        "matching_skills"
                    ]:

                        st.success(
                            ", ".join(
                                best_job[
                                    "matching_skills"
                                ]
                            )
                        )

                    else:

                        st.info(
                            "No matching skills."
                        )

                    st.write(
                        "**Skills to Improve:**"
                    )

                    if best_job[
                        "missing_skills"
                    ]:

                        st.warning(
                            ", ".join(
                                best_job[
                                    "missing_skills"
                                ]
                            )
                        )

                    else:

                        st.success(
                            "No missing skills! 🎉"
                        )

                st.divider()

                # =================================================
                # JOB CHART
                # =================================================

                st.subheader(
                    "📈 Job Match Scores"
                )

                if not results_df.empty:

                    chart_df = (
                        results_df
                        .head(10)
                        .sort_values(
                            "match_score"
                        )
                    )

                    fig = px.bar(
                        chart_df,
                        x="match_score",
                        y="job_title",
                        orientation="h",
                        title="Top 10 Job Matches",
                        labels={
                            "match_score":
                                "Match Score (%)",
                            "job_title":
                                "Job"
                        },
                        text="match_score"
                    )

                    fig.update_xaxes(
                        range=[0, 100]
                    )

                    fig.update_traces(
                        texttemplate="%{text}%",
                        textposition="outside"
                    )

                    st.plotly_chart(
                        fig,
                        use_container_width=True
                    )

                st.divider()

                # =================================================
                # SKILLS CHART
                # =================================================

                st.subheader(
                    "🧠 Your Technical Skills"
                )

                if resume_skills:

                    skill_df = pd.DataFrame(
                        {
                            "Skill":
                                resume_skills,
                            "Count":
                                [1] * len(
                                    resume_skills
                                )
                        }
                    )

                    fig_skills = px.bar(
                        skill_df,
                        x="Skill",
                        y="Count",
                        title="Detected Resume Skills",
                        text="Skill"
                    )

                    fig_skills.update_yaxes(
                        visible=False
                    )

                    fig_skills.update_traces(
                        textposition="outside"
                    )

                    st.plotly_chart(
                        fig_skills,
                        use_container_width=True
                    )

                else:

                    st.warning(
                        "No technical skills detected."
                    )

                st.divider()

                # =================================================
                # TOP JOB TABLE
                # =================================================

                st.subheader(
                    "🎯 Top Job Recommendations"
                )

                if not results_df.empty:

                    display_df = results_df[
                        [
                            "job_title",
                            "company",
                            "match_score",
                            "skill_score",
                            "text_similarity"
                        ]
                    ].head(10)

                    display_df.columns = [
                        "Job Title",
                        "Company",
                        "Final AI Score (%)",
                        "Skill Match (%)",
                        "NLP Similarity (%)"
                    ]

                    st.dataframe(
                        display_df,
                        use_container_width=True,
                        hide_index=True
                    )

        except Exception as e:

            st.error(
                f"Dashboard error: {e}"
            )


# ============================================================
# RESUME ANALYSIS
# ============================================================

elif page == "Resume Analysis":

    st.header(
        "📄 Resume Analysis"
    )

    uploaded_file = st.file_uploader(
        "Upload your resume",
        type=["pdf"],
        key="analysis_resume"
    )

    if uploaded_file is not None:

        try:

            resume_text = extract_text_from_pdf(
                uploaded_file
            )

            if resume_text:

                st.success(
                    "Resume text extracted successfully! ✅"
                )

                resume_info = (
                    extract_resume_information(
                        resume_text
                    )
                )

                st.subheader(
                    "👤 Candidate Information"
                )

                col1, col2, col3 = (
                    st.columns(3)
                )

                with col1:

                    st.write("**Name**")

                    st.info(
                        resume_info.get(
                            "name",
                            "Not detected"
                        )
                    )

                with col2:

                    st.write("**Email**")

                    st.info(
                        resume_info.get(
                            "email",
                            "Not detected"
                        )
                    )

                with col3:

                    st.write("**Phone**")

                    st.info(
                        resume_info.get(
                            "phone",
                            "Not detected"
                        )
                    )

                st.subheader(
                    "💻 Detected Skills"
                )

                skills = resume_info.get(
                    "skills",
                    []
                )

                if skills:

                    st.success(
                        ", ".join(skills)
                    )

                else:

                    st.warning(
                        "No technical skills detected."
                    )

                with st.expander(
                    "📃 View Extracted Resume Text"
                ):

                    st.text_area(
                        "Resume Content",
                        resume_text,
                        height=400
                    )

            else:

                st.warning(
                    "No text could be extracted "
                    "from this PDF."
                )

        except Exception as e:

            st.error(
                f"Error processing resume: {e}"
            )


# ============================================================
# JOB RECOMMENDATIONS
# ============================================================

elif page == "Job Recommendations":

    st.header(
        "💼 AI Job Recommendations"
    )

    st.write(
        "Upload your resume to find the jobs "
        "that best match your skills."
    )

    uploaded_file = st.file_uploader(
        "Upload your resume for job matching",
        type=["pdf"],
        key="job_resume"
    )

    if uploaded_file is not None:

        try:

            resume_text = extract_text_from_pdf(
                uploaded_file
            )

            if resume_text:

                resume_info = (
                    extract_resume_information(
                        resume_text
                    )
                )

                resume_skills = resume_info.get(
                    "skills",
                    []
                )

                jobs = load_jobs(
                    "data/jobs.csv"
                )

                results = rank_jobs(
                    resume_skills,
                    jobs,
                    resume_text
                )

                st.success(
                    "Resume analyzed successfully! ✅"
                )

                st.subheader(
                    "💻 Your Detected Skills"
                )

                if resume_skills:

                    st.write(
                        ", ".join(
                            resume_skills
                        )
                    )

                else:

                    st.warning(
                        "No technical skills detected."
                    )

                st.divider()

                st.subheader(
                    "🎯 Top Job Recommendations"
                )

                for index, job in enumerate(
                    results[:5],
                    start=1
                ):

                    st.markdown(
                        f"### {index}. 💼 "
                        f"{job['job_title']}"
                    )

                    st.write(
                        f"**Company:** "
                        f"{job['company']}"
                    )

                    st.write(
                        f"**Final AI Match Score:** "
                        f"{job['match_score']}%"
                    )

                    col1, col2 = (
                        st.columns(2)
                    )

                    with col1:

                        st.metric(
                            "🧠 Skill Match",
                            f"{job['skill_score']}%"
                        )

                    with col2:

                        st.metric(
                            "🔍 NLP Similarity",
                            f"{job['text_similarity']}%"
                        )

                    st.progress(
                        int(
                            min(
                                float(
                                    job[
                                        "match_score"
                                    ]
                                ),
                                100
                            )
                        )
                    )

                    st.write(
                        "**✅ Matching Skills:**"
                    )

                    if job[
                        "matching_skills"
                    ]:

                        st.success(
                            ", ".join(
                                job[
                                    "matching_skills"
                                ]
                            )
                        )

                    else:

                        st.info(
                            "No matching skills."
                        )

                    st.write(
                        "**📚 Skills to Improve:**"
                    )

                    if job[
                        "missing_skills"
                    ]:

                        st.warning(
                            ", ".join(
                                job[
                                    "missing_skills"
                                ]
                            )
                        )

                    else:

                        st.success(
                            "You have all required skills! 🎉"
                        )

                    with st.expander(
                        "View Job Description"
                    ):

                        st.write(
                            job["description"]
                        )

                    st.divider()

            else:

                st.warning(
                    "Could not extract text from resume."
                )

        except Exception as e:

            st.error(
                f"Job recommendation error: {e}"
            )


# ============================================================
# SKILL GAP ANALYSIS
# ============================================================

elif page == "Skill Gap Analysis":

    st.header(
        "📊 Skill Gap Analysis"
    )

    st.write(
        "Identify the skills you already have "
        "and the skills you should learn "
        "for a target job."
    )

    uploaded_file = st.file_uploader(
        "Upload your resume",
        type=["pdf"],
        key="skill_gap_resume"
    )

    if uploaded_file is not None:

        try:

            resume_text = extract_text_from_pdf(
                uploaded_file
            )

            if resume_text:

                resume_info = (
                    extract_resume_information(
                        resume_text
                    )
                )

                resume_skills = resume_info.get(
                    "skills",
                    []
                )

                jobs = load_jobs(
                    "data/jobs.csv"
                )

                st.subheader(
                    "🎯 Select Your Target Job"
                )

                selected_job = st.selectbox(
                    "Choose a job:",
                    jobs[
                        "job_title"
                    ].tolist()
                )

                selected_job_data = jobs[
                    jobs[
                        "job_title"
                    ] == selected_job
                ].iloc[0]

                required_skills = [
                    skill.strip()
                    for skill in str(
                        selected_job_data[
                            "required_skills"
                        ]
                    ).split(",")
                    if skill.strip()
                ]

                matching_skills = (
                    find_matching_skills(
                        resume_skills,
                        required_skills
                    )
                )

                missing_skills = (
                    find_missing_skills(
                        resume_skills,
                        required_skills
                    )
                )

                skill_score = calculate_match_score(
                    resume_skills,
                    required_skills
                )

                # Find AI result for selected job
                all_results = rank_jobs(
                    resume_skills,
                    jobs,
                    resume_text
                )

                selected_result = next(
                    (
                        result
                        for result in all_results
                        if result["job_title"]
                        == selected_job
                    ),
                    None
                )

                if selected_result:

                    final_score = (
                        selected_result[
                            "match_score"
                        ]
                    )

                    text_score = (
                        selected_result[
                            "text_similarity"
                        ]
                    )

                else:

                    final_score = skill_score
                    text_score = 0

                st.subheader(
                    f"📈 Your Match for "
                    f"{selected_job}"
                )

                st.metric(
                    "Skill Match Score",
                    f"{skill_score}%"
                )

                st.progress(
                    int(
                        min(
                            float(skill_score),
                            100
                        )
                    )
                )

                st.subheader(
                    "🤖 AI Compatibility"
                )

                col1, col2 = (
                    st.columns(2)
                )

                with col1:

                    st.metric(
                        "🔍 NLP Similarity",
                        f"{text_score}%"
                    )

                with col2:

                    st.metric(
                        "🎯 Final AI Score",
                        f"{final_score}%"
                    )

                st.divider()

                col1, col2 = (
                    st.columns(2)
                )

                with col1:

                    st.subheader(
                        "✅ Skills You Have"
                    )

                    if matching_skills:

                        for skill in matching_skills:

                            st.success(
                                f"✓ {skill}"
                            )

                    else:

                        st.info(
                            "No matching skills found."
                        )

                with col2:

                    st.subheader(
                        "📚 Skills You Need"
                    )

                    if missing_skills:

                        for skill in missing_skills:

                            st.warning(
                                f"○ {skill}"
                            )

                    else:

                        st.success(
                            "You have all required skills! 🎉"
                        )

                st.divider()

                st.subheader(
                    "💡 Learning Recommendation"
                )

                if missing_skills:

                    st.write(
                        f"To improve your chances for "
                        f"**{selected_job}**, focus on:"
                    )

                    for skill in missing_skills:

                        st.info(
                            f"📖 Learn **{skill}**"
                        )

                else:

                    st.success(
                        "🎉 Your skills cover all "
                        "requirements for this job!"
                    )

                with st.expander(
                    "📄 View Target Job Details"
                ):

                    st.write(
                        f"**Company:** "
                        f"{selected_job_data['company']}"
                    )

                    st.write(
                        f"**Description:** "
                        f"{selected_job_data['description']}"
                    )

                    st.write(
                        f"**Required Skills:** "
                        f"{selected_job_data['required_skills']}"
                    )

            else:

                st.warning(
                    "Could not extract resume text."
                )

        except Exception as e:

            st.error(
                f"Skill gap analysis error: {e}"
            )


# ============================================================
# AI RESUME IMPROVEMENT
# ============================================================

elif page == "AI Resume Improvement":

    st.header(
        "🤖 AI Resume Improvement"
    )

    st.write(
        "Analyze your resume and get personalized "
        "suggestions to improve your profile."
    )

    uploaded_file = st.file_uploader(
        "Upload your resume",
        type=["pdf"],
        key="improvement_resume"
    )

    if uploaded_file is not None:

        try:

            resume_text = extract_text_from_pdf(
                uploaded_file
            )

            if resume_text:

                resume_info = (
                    extract_resume_information(
                        resume_text
                    )
                )

                resume_skills = resume_info.get(
                    "skills",
                    []
                )

                jobs = load_jobs(
                    "data/jobs.csv"
                )

                results = rank_jobs(
                    resume_skills,
                    jobs,
                    resume_text
                )

                if results:

                    best_job = results[0]

                    best_match_score = (
                        best_job[
                            "match_score"
                        ]
                    )

                else:

                    best_job = None
                    best_match_score = 0

                # ------------------------------------------------
                # AI ANALYZER
                # ------------------------------------------------

                analysis = analyze_resume(
                    resume_text,
                    resume_info,
                    best_match_score,
                    best_job
                )

                st.success(
                    "Resume analysis completed! ✅"
                )

                # ------------------------------------------------
                # RESUME SCORE
                # ------------------------------------------------

                st.subheader(
                    "⭐ Resume Score"
                )

                st.metric(
                    "Best Job Compatibility",
                    f"{best_match_score}%"
                )

                st.progress(
                    int(
                        min(
                            float(
                                best_match_score
                            ),
                            100
                        )
                    )
                )

                # ------------------------------------------------
                # STRENGTHS
                # ------------------------------------------------

                st.subheader(
                    "💪 Resume Strengths"
                )

                if analysis["strengths"]:

                    for strength in analysis[
                        "strengths"
                    ]:

                        st.success(
                            f"✓ {strength}"
                        )

                else:

                    st.info(
                        "No specific strengths detected."
                    )

                # ------------------------------------------------
                # IMPROVEMENTS
                # ------------------------------------------------

                st.subheader(
                    "📈 Recommended Improvements"
                )

                if analysis["suggestions"]:

                    for suggestion in analysis[
                        "suggestions"
                    ]:

                        st.warning(
                            f"💡 {suggestion}"
                        )

                else:

                    st.success(
                        "Your resume looks strong! 🎉"
                    )

                # ------------------------------------------------
                # SKILL GAPS
                # ------------------------------------------------

                st.subheader(
                    "📚 Skills to Improve"
                )

                if analysis["missing_skills"]:

                    for skill in analysis[
                        "missing_skills"
                    ]:

                        st.warning(
                            f"📚 {skill}"
                        )

                else:

                    st.success(
                        "No major skill gaps detected! 🎉"
                    )

                # ------------------------------------------------
                # LEARNING
                # ------------------------------------------------

                st.subheader(
                    "🎓 Learning Recommendations"
                )

                for item in analysis[
                    "learning_recommendations"
                ]:

                    st.info(
                        f"📖 **{item['skill']}** — "
                        f"{item['recommendation']}"
                    )

                # ------------------------------------------------
                # PROJECTS
                # ------------------------------------------------

                st.subheader(
                    "🚀 Recommended Projects"
                )

                for project in analysis[
                    "project_recommendations"
                ]:

                    st.info(
                        f"💡 {project}"
                    )

                # ------------------------------------------------
                # DETECTED SKILLS
                # ------------------------------------------------

                st.subheader(
                    "🧠 Detected Skills"
                )

                if resume_skills:

                    st.success(
                        ", ".join(
                            resume_skills
                        )
                    )

                else:

                    st.warning(
                        "No skills detected."
                    )

                # ------------------------------------------------
                # TARGET JOB
                # ------------------------------------------------

                if best_job:

                    st.divider()

                    st.subheader(
                        "🏆 Recommended Target Job"
                    )

                    st.success(
                        f"💼 **{best_job['job_title']}** "
                        f"at **{best_job['company']}**"
                    )

                    st.write(
                        f"**AI Match:** "
                        f"{best_job['match_score']}%"
                    )

                    st.write(
                        f"**Skill Match:** "
                        f"{best_job['skill_score']}%"
                    )

                    st.write(
                        f"**NLP Similarity:** "
                        f"{best_job['text_similarity']}%"
                    )

            else:

                st.warning(
                    "Could not extract text from resume."
                )

        except Exception as e:

            st.error(
                f"Resume improvement error: {e}"
            )