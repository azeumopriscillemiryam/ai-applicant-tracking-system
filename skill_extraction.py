
import re

from preprocessing import normalize_text


SKILLS = [

    # Programming
    "Python",
    "R",
    "SQL",
    "Java",
    "C++",
    "C#",
    "JavaScript",

    # Data Science
    "Data Science",
    "Data Analysis",
    "Machine Learning",
    "Deep Learning",
    "Statistical Modeling",
    "Statistics",
    "Regression",
    "Classification",
    "Time Series",
    "Forecasting",
    "Predictive Analytics",
    "Econometrics",

    # Libraries
    "Pandas",
    "NumPy",
    "SciPy",
    "Scikit-learn",
    "TensorFlow",
    "PyTorch",
    "Matplotlib",
    "Seaborn",

    # Business Intelligence
    "Power BI",
    "Tableau",
    "Excel",
    "DAX",
    "Power Query",

    # Databases and tools
    "PostgreSQL",
    "MySQL",
    "SQLite",
    "MongoDB",
    "Git",
    "GitHub",
    "Docker",
    "Streamlit",

    # French terminology
    "Analyse de données",
    "Statistiques",
    "Modélisation statistique",
    "Analyse prédictive",
    "Économétrie",
    "Séries temporelles"
]


def extract_skills(text, vocabulary=None):

    text = normalize_text(text)

    vocabulary = (
        SKILLS if vocabulary is None else vocabulary
    )

    detected = set()

    for skill in vocabulary:

        normalized = normalize_text(skill)

        pattern = (
            r"(?<!\w)"
            + re.escape(normalized)
            + r"(?!\w)"
        )

        if re.search(pattern, text):

            detected.add(normalized)

    return sorted(detected)


if __name__ == "__main__":

    sample = (
        "Data Scientist with knowledge of Python, "
        "SQL, Power BI and Machine Learning."
    )

    print("Detected Skills:")

    for skill in extract_skills(sample):
        print("-", skill)
