def calculate_ats_score(resume_score, skills):
    """
    Calculates an ATS (Applicant Tracking System) score.
    """

    score = resume_score

    # Bonus for number of detected skills
    score += min(len(skills) * 2, 20)

    # Keep score between 0 and 100
    score = min(score, 100)

    return round(score, 2)