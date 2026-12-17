
# TalentMatch AI

## Intelligent Applicant Tracking System

AI Internship - Week 4

Intelligent Agents, Speech AI & Capstone Systems

## Project Overview

TalentMatch AI is an intelligent applicant
tracking and document analysis system developed
using Python, Natural Language Processing,
statistical text modeling and Streamlit.

The application supports human recruitment
workflows through resume parsing, technical
skill extraction, document similarity analysis,
application tracking and deadline monitoring.

## Objectives

- Extract text from resumes.
- Clean and normalize textual information.
- Identify technical skills.
- Compare resumes and job descriptions.
- Manage application lifecycles.
- Monitor review deadlines and interviews.
- Provide statistical recruitment dashboards.

## NLP and Statistical Methods

- Text preprocessing
- Tokenization
- TF-IDF vectorization
- Cosine similarity
- Jaccard similarity
- Required skill coverage
- Descriptive statistics

## Architecture

Resume Upload
    -> Document Parsing
    -> Text Preprocessing
    -> Feature Extraction
    -> Document Similarity Analysis
    -> Human Review

Applicant Tracking
    -> SQLite Database
    -> Recruitment Analytics
    -> Deadline Monitoring
    -> Streamlit Dashboard

## Supported Document Formats

- PDF
- DOCX
- TXT

## Application Features

- Resume parsing
- Technical keyword extraction
- Document similarity analysis
- Required skill coverage
- Application management
- Interview scheduling
- Deadline alerts
- Recruitment statistics
- CSV export
- Automated unit tests

## Application Lifecycle

- Applied
- Interview
- Selected
- Rejected

Application status changes are performed
manually by the recruiter.

## Installation

    pip install -r requirements.txt

## Initialize Database

    python database.py

## Test Matching Engine

    python matching_engine.py

## Launch the Application

    streamlit run app.py

## Run Automated Tests

    python -m pytest -v

## Technologies

- Python
- Pandas
- NumPy
- Scikit-learn
- SQLite
- PyPDF
- Python-docx
- Streamlit
- Pytest
- GitHub Codespaces

## Responsible AI and Data Privacy

The application measures textual overlap
rather than candidate quality or job suitability.

It does not make automated hiring decisions
or infer personality characteristics.

Resume contents are not saved to the database.

Applicant tracking uses pseudonymous identifiers.

Synthetic resumes and fictional applicant
records are used for testing and demonstration.

## Limitations

Keyword matching may not identify synonyms
or implicit skills.

A missing keyword does not demonstrate
a missing professional qualification.

TF-IDF is fitted separately for each document pair.

The similarity measures are not validated
predictors of job performance and are not
intended for automatic candidate ranking.

Scanned PDF files may require OCR.

## Future Improvements

- Semantic embeddings
- Multilingual skill normalization
- OCR for scanned resumes
- User authentication
- Role-based access control
- Document analysis validation

## Conclusion

This project demonstrates the practical
application of statistical text modeling,
Natural Language Processing, information
retrieval, database management and
recruitment analytics.

## Author

Your Full Name

Data Science & Statistical Modeling
