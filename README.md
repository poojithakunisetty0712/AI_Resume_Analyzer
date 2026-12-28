
# AI Resume Analyzer

## About the Project
AI Resume Analyzer is a Python-based web application built using Streamlit. It analyzes a resume against a job description and identifies matching and missing skills.

## Features
- Upload a resume in PDF format
- Enter a job description
- Calculate a resume skill-matching score
- Display matched and missing skills
- Visualize skill analysis using a bar chart
- Generate and download a PDF analysis report
- Provide suggestions for improving skills

## Technologies Used
- Python
- Streamlit
- Pandas
- PyPDF2
- Matplotlib
- ReportLab

## Installation

Install the required libraries:

```bash
python -m pip install -r requirements.txt
```

## Run the Application

```bash
python -m streamlit run app.py
```

## Project Structure

```text
AI_Resume_Analyzer/
├── app.py
├── resume_analyzer.py
├── requirements.txt
├── README.md
└── skills.csv
```

## Note
The matching score is based on keyword matching between the resume and job description. It is an initial screening aid, not a hiring decision.
