
from sklearn.feature_extraction.text import (
    TfidfVectorizer
)

from sklearn.metrics.pairwise import cosine_similarity

from preprocessing import clean_text, normalize_text
from skill_extraction import extract_skills, SKILLS


def calculate_cosine_score(resume, job_description):

    documents = [
        clean_text(resume),
        clean_text(job_description)
    ]

    if not all(documents):
        return 0.0

    vectorizer = TfidfVectorizer(
        ngram_range=(1, 2),
        token_pattern=r"(?u)\b\w[\w+#]*"
    )

    try:

        matrix = vectorizer.fit_transform(documents)

    except ValueError:

        return 0.0

    similarity = cosine_similarity(
        matrix[0:1],
        matrix[1:2]
    )[0][0]

    return float(similarity)


def calculate_jaccard(set_a, set_b):

    union = set_a | set_b

    if not union:
        return None

    return len(set_a & set_b) / len(union)


def analyze_match(
    resume,
    job_description,
    required_skills
):

    required = {
        normalize_text(skill)
        for skill in required_skills
        if skill.strip()
    }

    vocabulary = list(SKILLS) + list(required)

    resume_skills = set(
        extract_skills(resume, vocabulary)
    )

    job_skills = set(
        extract_skills(job_description, vocabulary)
    ) | required

    matched = resume_skills & required

    not_found = required - resume_skills

    coverage = (
        len(matched) / len(required)
        if required
        else None
    )

    jaccard = calculate_jaccard(
        resume_skills,
        job_skills
    )

    cosine = calculate_cosine_score(
        resume,
        job_description
    )

    return {
        "cosine_similarity": cosine,
        "jaccard_similarity": jaccard,
        "skill_coverage": coverage,
        "resume_skills": sorted(resume_skills),
        "matched_skills": sorted(matched),
        "skills_not_found": sorted(not_found)
    }


if __name__ == "__main__":

    resume = (
        "Master in Data Science. "
        "Python, SQL, Statistics, Power BI."
    )

    job = (
        "Data Scientist with Python, SQL, Statistics, "
        "Power BI and Machine Learning skills."
    )

    result = analyze_match(
        resume,
        job,
        [
            "Python",
            "SQL",
            "Statistics",
            "Power BI",
            "Machine Learning"
        ]
    )

    for key, value in result.items():

        print(key, ":", value)
