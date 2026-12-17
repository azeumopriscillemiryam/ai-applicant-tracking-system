
import sqlite3
import re
import pandas as pd

from datetime import date
from pathlib import Path


DB_PATH = Path("data/ats.db")

STATUSES = [
    "Applied",
    "Interview",
    "Selected",
    "Rejected"
]


def connect(db_path=DB_PATH):

    path = Path(db_path)
    path.parent.mkdir(parents=True, exist_ok=True)

    return sqlite3.connect(str(path))


def init_db(db_path=DB_PATH):

    with connect(db_path) as conn:

        conn.execute("""
            CREATE TABLE IF NOT EXISTS applicants (
                candidate_id TEXT PRIMARY KEY,
                status TEXT NOT NULL,
                applied_date TEXT NOT NULL,
                deadline TEXT,
                interview_date TEXT
            )
        """)


def validate_date(value):

    if value is None or value == "":
        return None

    return date.fromisoformat(str(value)).isoformat()


def add_applicant(
    candidate_id,
    deadline=None,
    db_path=DB_PATH
):

    if not re.fullmatch(r"C-\d{3,}", candidate_id):
        raise ValueError(
            "Use a pseudonymous ID such as C-001."
        )

    deadline = validate_date(deadline)

    init_db(db_path)

    with connect(db_path) as conn:

        conn.execute("""
            INSERT INTO applicants (
                candidate_id,
                status,
                applied_date,
                deadline
            )
            VALUES (?, ?, ?, ?)
        """, (
            candidate_id,
            "Applied",
            date.today().isoformat(),
            deadline
        ))


def update_status(
    candidate_id,
    status,
    deadline=None,
    interview_date=None,
    db_path=DB_PATH
):

    if status not in STATUSES:
        raise ValueError("Invalid status.")

    deadline = validate_date(deadline)
    interview_date = validate_date(interview_date)

    with connect(db_path) as conn:

        cursor = conn.execute("""
            UPDATE applicants
            SET status = ?,
                deadline = ?,
                interview_date = ?
            WHERE candidate_id = ?
        """, (
            status,
            deadline,
            interview_date,
            candidate_id
        ))

        if cursor.rowcount == 0:
            raise ValueError("Candidate not found.")


def get_applicants(db_path=DB_PATH):

    init_db(db_path)

    with connect(db_path) as conn:

        return pd.read_sql_query(
            """
            SELECT * FROM applicants
            ORDER BY applied_date, candidate_id
            """,
            conn
        )


if __name__ == "__main__":

    init_db()

    print("Database initialized successfully.")

    print(get_applicants())
