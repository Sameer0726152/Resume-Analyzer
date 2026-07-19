from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


def compute_similarity(resume_tokens: list[str], jd_tokens: list[str]) -> float:
    resume_text = " ".join(resume_tokens)
    jd_text = " ".join(jd_tokens)

    vectorizer = TfidfVectorizer()
    tfidf_matrix = vectorizer.fit_transform([resume_text, jd_text])

    score = cosine_similarity(tfidf_matrix[0], tfidf_matrix[1])[0][0]

    return round(float(score), 4)


if __name__ == "__main__":
    import sys
    sys.path.insert(0, ".")
    from src.extractor import extract_resume_text
    from src.preprocessor import preprocess_text

    resume_raw = extract_resume_text(sys.argv[1])

    job_description = """
    We are looking for a Data Science Intern with strong Python skills.
    Experience with Pandas, NumPy, and scikit-learn is required.
    The candidate should have worked on data cleaning pipelines and
    have exposure to SQL and Git. Experience improving model accuracy
    through hyperparameter tuning is a plus.
    """

    resume_tokens = preprocess_text(resume_raw)
    jd_tokens = preprocess_text(job_description)

    score = compute_similarity(resume_tokens, jd_tokens)
    print(f"Match score: {score} ({score * 100:.1f}%)")