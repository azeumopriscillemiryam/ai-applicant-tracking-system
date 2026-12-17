
import sqlite3
import streamlit as st

from datetime import date

from resume_parser import extract_text
from matching_engine import analyze_match

from database import (
    init_db,
    add_applicant,
    update_status,
    get_applicants,
    STATUSES
)

from analytics import (
    recruitment_summary,
    status_distribution,
    overdue_applicants
)


st.set_page_config(
    page_title="TalentMatch AI",
    page_icon="📊",
    layout="wide"
)

init_db()

st.title("TalentMatch AI")

st.subheader(
    "Intelligent Applicant Tracking System"
)

st.caption(
    "IBM AI Internship | Week 4 | "
    "Data Science & Statistical Modeling"
)

st.sidebar.header("Navigation")

page = st.sidebar.radio(
    "Select Page",
    [
        "Dashboard",
        "Resume Analysis",
        "Applicant Tracking",
        "Deadline Monitoring"
    ]
)

st.sidebar.divider()

st.sidebar.info(
    "Document analysis supports human review. "
    "The system does not make hiring decisions."
)

applicants = get_applicants()


def show_percentage(label, score):

    st.metric(
        label,
        f"{score * 100:.2f}%"
        if score is not None
        else "N/A"
    )


# DASHBOARD

if page == "Dashboard":

    st.header("Recruitment Dashboard")

    summary = recruitment_summary(applicants)

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Total Applicants",
        summary["total"]
    )

    col2.metric(
        "Applied",
        summary["applied"]
    )

    col3.metric(
        "Interviews",
        summary["interview"]
    )

    col4.metric(
        "Selected",
        summary["selected"]
    )

    col5, col6, col7 = st.columns(3)

    col5.metric(
        "Rejected",
        summary["rejected"]
    )

    col6.metric(
        "Selection Rate",
        f"{summary['selection_rate']:.1%}"
    )

    col7.metric(
        "Overdue Applications",
        len(overdue_applicants(applicants))
    )

    st.subheader("Application Status Distribution")

    st.bar_chart(
        status_distribution(applicants)
    )

    st.subheader("Application Records")

    st.dataframe(
        applicants,
        hide_index=True
    )

    st.download_button(
        "Export Application Records",
        applicants.to_csv(index=False),
        file_name="applicants.csv",
        mime="text/csv"
    )


# RESUME ANALYSIS

elif page == "Resume Analysis":

    st.header("Resume and Job Description Analysis")

    uploaded_file = st.file_uploader(
        "Upload a resume",
        type=["pdf", "docx", "txt"]
    )

    if st.button("Extract Resume Text"):

        if uploaded_file is not None:

            try:

                st.session_state["professional_text"] = (
                    extract_text(
                        uploaded_file.getvalue(),
                        uploaded_file.name
                    )
                )

                st.success("Text extracted successfully.")

            except Exception as error:

                st.error(str(error))

        else:

            st.warning("Upload a document first.")

    if st.button("Load Sample Resume"):

        st.session_state["professional_text"] = (
            "Master in Data Science and Statistical "
            "Modeling. Technical skills include Python, "
            "SQL, Statistics, Excel and Power BI. "
            "Academic projects include regression "
            "analysis and data visualization."
        )

    st.warning(
        "Review the extracted text and remove names, "
        "contact details and personal or sensitive "
        "information before analysis."
    )

    resume = st.text_area(
        "Professional qualifications only",
        key="professional_text",
        height=250
    )

    job = st.text_area(
        "Job Description",
        value=(
            "Data Scientist with technical skills in "
            "Python, SQL, Statistics, Power BI "
            "and Machine Learning."
        ),
        height=180
    )

    required = st.text_input(
        "Required technical skills, separated by commas",
        value=(
            "Python, SQL, Statistics, "
            "Power BI, Machine Learning"
        )
    )

    if st.button(
        "Analyze Document Match",
        type="primary"
    ):

        if not resume.strip() or not job.strip():

            st.warning(
                "Provide the resume and job description."
            )

        else:

            skills = [
                item.strip()
                for item in required.split(",")
                if item.strip()
            ]

            result = analyze_match(
                resume,
                job,
                skills
            )

            col1, col2, col3 = st.columns(3)

            with col1:
                show_percentage(
                    "Cosine Similarity",
                    result["cosine_similarity"]
                )

            with col2:
                show_percentage(
                    "Skill Coverage",
                    result["skill_coverage"]
                )

            with col3:
                show_percentage(
                    "Jaccard Similarity",
                    result["jaccard_similarity"]
                )

            st.subheader("Technical Skills Identified")

            st.write(
                ", ".join(result["resume_skills"])
                or "No listed skills found."
            )

            st.subheader("Required Skills Found")

            for skill in result["matched_skills"]:

                st.write("✅", skill)

            st.subheader("Required Skills Not Found")

            for skill in result["skills_not_found"]:

                st.write("🔎 Verify:", skill)

            st.info(
                "Use these findings to prepare "
                "job-related clarification questions. "
                "Missing keywords do not establish "
                "that a candidate lacks a skill."
            )

            st.caption(
                "Similarity measures document overlap, "
                "not job performance or suitability. "
                "These results are not saved to the database."
            )


# APPLICANT TRACKING

elif page == "Applicant Tracking":

    st.header("Applicant Tracking")

    with st.form("new_applicant"):

        candidate_id = st.text_input(
            "Candidate ID",
            placeholder="C-001"
        )

        deadline = st.date_input(
            "Application Review Deadline",
            value=None
        )

        submitted = st.form_submit_button(
            "Register Application"
        )

        if submitted:

            try:

                add_applicant(
                    candidate_id.strip(),
                    deadline
                )

                st.success("Application registered.")

                st.rerun()

            except sqlite3.IntegrityError:

                st.error(
                    "Candidate ID already exists."
                )

            except ValueError as error:

                st.error(str(error))

    st.divider()

    if applicants.empty:

        st.info("No applications registered yet.")

    else:

        st.subheader("Update Application Status")

        selected = st.selectbox(
            "Select Candidate",
            applicants["candidate_id"].tolist()
        )

        row = applicants.loc[
            applicants["candidate_id"] == selected
        ].iloc[0]

        with st.form(f"update_{selected}"):

            status = st.selectbox(
                "Application Status",
                STATUSES,
                index=STATUSES.index(row["status"])
            )

            deadline = st.date_input(
                "Review Deadline",
                value=(
                    date.fromisoformat(row["deadline"])
                    if row["deadline"] else None
                )
            )

            interview = st.date_input(
                "Interview Date",
                value=(
                    date.fromisoformat(row["interview_date"])
                    if row["interview_date"] else None
                )
            )

            updated = st.form_submit_button(
                "Save Changes"
            )

            if updated:

                update_status(
                    selected,
                    status,
                    deadline,
                    interview
                )

                st.success("Application updated.")

                st.rerun()

    st.dataframe(
        get_applicants(),
        hide_index=True
    )


# DEADLINE MONITORING

elif page == "Deadline Monitoring":

    st.header("Deadline Monitoring")

    overdue = overdue_applicants(applicants)

    st.metric(
        "Overdue Applications",
        len(overdue)
    )

    if overdue.empty:

        st.success("No overdue applications.")

    else:

        st.warning(
            "Some application review deadlines "
            "require attention."
        )

        st.dataframe(
            overdue,
            hide_index=True
        )

    st.subheader("Scheduled Interviews")

    interviews = applicants[
        (applicants["status"] == "Interview")
        & applicants["interview_date"].notna()
        & (
            applicants["interview_date"].fillna("")
            >= date.today().isoformat()
        )
    ]

    st.dataframe(
        interviews.sort_values("interview_date"),
        hide_index=True
    )


st.divider()

st.caption(
    "TalentMatch AI | NLP | Statistical Modeling | "
    "SQLite | Streamlit"
)
