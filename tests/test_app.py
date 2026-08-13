from utils.job_matcher import (
    load_jobs,
    calculate_job_matches
)


def test_job_matching():

    jobs = load_jobs("data/jobs.csv")

    resume_text = """
    Python Machine Learning Data Science
    Pandas NumPy SQL Database
    Artificial Intelligence
    """

    results = calculate_job_matches(
        resume_text,
        jobs
    )

    assert not results.empty

    assert "match_score" in results.columns

    assert results["match_score"].max() >= 0