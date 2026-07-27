from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Job Database
JOB_ROLES = {
    "AI Engineer": "python machine learning deep learning tensorflow pytorch docker aws",
    "Data Scientist": "python pandas numpy sql machine learning data science",
    "Data Analyst": "python sql excel power bi pandas",
    "Web Developer": "html css javascript react node.js",
    "Backend Developer": "python django flask fastapi mysql postgresql",
    "Cloud Engineer": "aws docker kubernetes linux python",
    "Software Engineer": "python java c++ sql git github"
}


def recommend_jobs(skills):

    if not skills:
        return {}

    resume = " ".join(skills).lower()

    documents = [resume] + list(JOB_ROLES.values())

    vectorizer = TfidfVectorizer()

    tfidf = vectorizer.fit_transform(documents)

    similarity = cosine_similarity(tfidf[0:1], tfidf[1:]).flatten()

    scores = {}

    for job, score in zip(JOB_ROLES.keys(), similarity):
        scores[job] = round(score * 100, 2)

    return dict(sorted(scores.items(), key=lambda x: x[1], reverse=True))
def calculate_resume_score(job_scores):
    """
    Returns the highest job match score as the resume score.
    """

    if not job_scores:
        return 0

    return max(job_scores.values())
