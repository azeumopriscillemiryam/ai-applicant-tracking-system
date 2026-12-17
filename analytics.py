
import pandas as pd

from datetime import date
from database import STATUSES


def recruitment_summary(applicants):

    counts = (
        applicants["status"]
        .value_counts()
        .reindex(STATUSES, fill_value=0)
    )

    total = len(applicants)

    selected = int(counts["Selected"])

    return {
        "total": total,
        "applied": int(counts["Applied"]),
        "interview": int(counts["Interview"]),
        "selected": selected,
        "rejected": int(counts["Rejected"]),
        "selection_rate": (
            selected / total
            if total else 0.0
        )
    }


def status_distribution(applicants):

    return (
        applicants["status"]
        .value_counts()
        .reindex(STATUSES, fill_value=0)
    )


def overdue_applicants(applicants):

    deadlines = pd.to_datetime(
        applicants["deadline"],
        errors="coerce"
    )

    today = pd.Timestamp(date.today())

    active = applicants["status"].isin([
        "Applied",
        "Interview"
    ])

    return applicants[
        active & deadlines.notna() & (deadlines < today)
    ].copy()
