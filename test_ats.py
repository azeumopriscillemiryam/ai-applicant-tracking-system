
from io import BytesIO

import pytest

from docx import Document

from resume_parser import extract_text
from preprocessing import clean_text
from skill_extraction import extract_skills

from matching_engine import (
    calculate_cosine_score,
    calculate_jaccard,
    analyze_match
)

from database import (
    init_db,
    add_applicant,
    update_status,
    get_applicants
)

from analytics import overdue_applicants


def test_text_preprocessing():

    assert clean_text(
        "  PYTHON, SQL!  "
    ) == "python sql"


def test_txt_parser():

    data = b"Python and Data Science"

    assert extract_text(
        data, "resume.txt"
    ) == "Python and Data Science"


def test_docx_parser():

    document = Document()

    document.add_paragraph("Python and SQL")

    output = BytesIO()

    document.save(output)

    assert "Python and SQL" in extract_text(
        output.getvalue(),
        "resume.docx"
    )


def test_skill_extraction():

    result = extract_skills(
        "Python, SQL and Power BI"
    )

    assert "python" in result
    assert "sql" in result
    assert "power bi" in result


def test_keyword_boundaries():

    result = extract_skills(
        "NoSQL",
        ["SQL"]
    )

    assert "sql" not in result


def test_cosine_similarity():

    score = calculate_cosine_score(
        "Python SQL Statistics",
        "Python SQL Statistics"
    )

    assert score == pytest.approx(1.0)


def test_jaccard_similarity():

    score = calculate_jaccard(
        {"python", "sql"},
        {"python", "sql", "excel", "r"}
    )

    assert score == pytest.approx(0.5)


def test_skill_coverage():

    result = analyze_match(
        "Python SQL Statistics Power BI",
        "Python SQL Statistics Power BI Machine Learning",
        [
            "Python",
            "SQL",
            "Statistics",
            "Power BI",
            "Machine Learning"
        ]
    )

    assert result["skill_coverage"] == pytest.approx(0.8)

    assert "machine learning" in result["skills_not_found"]


def test_database_workflow(tmp_path):

    db = tmp_path / "test.db"

    init_db(db)

    add_applicant(
        "C-001",
        deadline="2030-01-01",
        db_path=db
    )

    update_status(
        "C-001",
        "Interview",
        deadline="2030-01-01",
        interview_date="2029-12-20",
        db_path=db
    )

    applicants = get_applicants(db)

    assert len(applicants) == 1

    assert applicants.iloc[0]["status"] == "Interview"


def test_overdue_application(tmp_path):

    db = tmp_path / "test.db"

    init_db(db)

    add_applicant(
        "C-002",
        deadline="2000-01-01",
        db_path=db
    )

    applicants = get_applicants(db)

    overdue = overdue_applicants(applicants)

    assert len(overdue) == 1
