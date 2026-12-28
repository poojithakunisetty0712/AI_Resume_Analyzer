
import pandas as pd
import re

# Load skills dataset
skills_data = pd.read_csv("skills.csv")

# Extract text from resume and job description
def extract_skills(text):

    text = text.lower()

    found_skills = []

    for skill in skills_data["skill"]:

        pattern = r"(?<!\w)" + re.escape(skill.lower()) + r"(?!\w)"

        if re.search(pattern, text):
            found_skills.append(skill)

    return found_skills


# Compare resume skills with job skills
def analyze_resume(resume_text, job_description):

    resume_skills = extract_skills(resume_text)

    job_skills = extract_skills(job_description)

    matched_skills = []

    missing_skills = []

    for skill in job_skills:

        if skill in resume_skills:
            matched_skills.append(skill)

        else:
            missing_skills.append(skill)

    # Calculate matching percentage
    if len(job_skills) > 0:

        score = (
            len(matched_skills) / len(job_skills)
        ) * 100

    else:
        score = 0

    return resume_skills, matched_skills, missing_skills, score
