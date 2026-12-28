
import streamlit as st
import pandas as pd
import PyPDF2
import io

from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas

from resume_analyzer import analyze_resume


# --------------------------------
# 1. PAGE CONFIGURATION
# --------------------------------

st.set_page_config(
    page_title="AI Resume Analyzer",
    page_icon="📄",
    layout="wide"
)


# --------------------------------
# 2. CUSTOM CSS
# --------------------------------

st.markdown("""
<style>

.stApp {
    background: linear-gradient(135deg, #101827, #202d45);
    color: white;
}

h1, h2, h3 {
    color: #60a5fa !important;
}

.stButton button {
    background-color: #2563eb;
    color: white;
    border-radius: 10px;
    border: none;
}

</style>
""", unsafe_allow_html=True)


# --------------------------------
# 3. HEADER
# --------------------------------

st.title("📄 AI Resume Analyzer")

st.markdown(
    "### Analyze your resume and discover your skill match!"
)

st.write(
    "Upload your resume, enter a job description "
    "and explore your skill matching results."
)

st.divider()


# --------------------------------
# 4. RESUME UPLOAD
# --------------------------------

st.subheader("📂 Upload Your Resume")

uploaded_file = st.file_uploader(
    "Choose your resume PDF",
    type=["pdf"]
)


# --------------------------------
# 5. JOB DESCRIPTION
# --------------------------------

st.subheader("💼 Job Description")

job_description = st.text_area(
    "Paste the job description here",
    placeholder="Enter the job requirements and skills...",
    height=200
)


# --------------------------------
# 6. ANALYZE BUTTON
# --------------------------------

if st.button("🔍 Analyze My Resume"):

    if uploaded_file is None:

        st.warning("Please upload your resume.")

    elif not job_description.strip():

        st.warning("Please enter a job description.")

    else:

        try:

            # Read PDF
            pdf_reader = PyPDF2.PdfReader(uploaded_file)

            resume_text = ""

            for page in pdf_reader.pages:

                resume_text += page.extract_text() or ""

            if not resume_text.strip():

                st.error(
                    "No readable text found in this PDF. "
                    "Please upload a text-based PDF."
                )

            else:

                # Analyze resume
                (
                    resume_skills,
                    matched_skills,
                    missing_skills,
                    score
                ) = analyze_resume(
                    resume_text,
                    job_description
                )

                # Store results
                st.session_state.analysis = {
                    "resume_skills": resume_skills,
                    "matched_skills": matched_skills,
                    "missing_skills": missing_skills,
                    "score": score
                }

        except Exception as e:

            st.error(f"Error: {e}")


# --------------------------------
# 7. DISPLAY RESULTS
# --------------------------------

if "analysis" in st.session_state:

    result = st.session_state.analysis

    resume_skills = result["resume_skills"]

    matched_skills = result["matched_skills"]

    missing_skills = result["missing_skills"]

    score = result["score"]

    st.divider()

    st.header("📊 Resume Analysis Dashboard")


    # Matching score

    st.subheader("🎯 Resume Matching Score")

    st.metric(
        "Skill Matching Percentage",
        f"{score:.2f}%"
    )

    st.progress(score / 100)


    # Dashboard metrics

    st.subheader("📈 Analysis Overview")

    col1, col2, col3 = st.columns(3)

    with col1:

        st.metric(
            "Required Skills",
            len(matched_skills) + len(missing_skills)
        )

    with col2:

        st.metric(
            "Matched Skills",
            len(matched_skills)
        )

    with col3:

        st.metric(
            "Missing Skills",
            len(missing_skills)
        )


    st.divider()


    # Chart

    st.subheader("📊 Skill Matching Overview")

    chart_data = pd.DataFrame({
        "Category": [
            "Matched Skills",
            "Missing Skills"
        ],

        "Count": [
            len(matched_skills),
            len(missing_skills)
        ]
    })

    st.bar_chart(
        chart_data.set_index("Category")
    )


    st.divider()


    # Skills details

    st.subheader("🛠️ Skills Analysis")

    col1, col2 = st.columns(2)

    with col1:

        st.markdown("### ✅ Matched Skills")

        if matched_skills:

            for skill in matched_skills:

                st.success(skill)

        else:

            st.write("No matching skills found.")


    with col2:

        st.markdown("### 📚 Missing Skills")

        if missing_skills:

            for skill in missing_skills:

                st.warning(skill)

        else:

            st.success("All identified skills matched!")


    st.divider()


    # Improvement suggestions

    st.subheader("💡 Improvement Suggestions")

    if missing_skills:

        st.write(
            "Consider learning or gaining practical experience "
            "with these skills:"
        )

        for skill in missing_skills:

            st.write("•", skill)

    else:

        st.success(
            "Your resume contains all identified skills "
            "from this job description!"
        )


    st.info(
        "Note: This matching score measures keyword overlap. "
        "It does not measure overall resume quality or predict "
        "job selection."
    )


    # --------------------------------
    # 8. PDF REPORT GENERATION
    # --------------------------------

    st.divider()

    st.subheader("📥 Download Analysis Report")

    def create_pdf_report():

        buffer = io.BytesIO()

        pdf = canvas.Canvas(
            buffer,
            pagesize=A4
        )

        width, height = A4

        y = height - 50

        pdf.setFont("Helvetica-Bold", 18)

        pdf.drawString(
            50, y,
            "AI Resume Analysis Report"
        )

        y -= 40

        pdf.setFont("Helvetica", 12)

        pdf.drawString(
            50, y,
            f"Matching Score: {score:.2f}%"
        )

        y -= 30

        pdf.drawString(
            50, y,
            f"Total Resume Skills: {len(resume_skills)}"
        )

        y -= 30

        pdf.drawString(
            50, y,
            f"Matched Skills: {len(matched_skills)}"
        )

        y -= 30

        pdf.drawString(
            50, y,
            f"Missing Skills: {len(missing_skills)}"
        )

        y -= 40

        pdf.setFont("Helvetica-Bold", 13)

        pdf.drawString(
            50, y,
            "Matched Skills:"
        )

        y -= 25

        pdf.setFont("Helvetica", 11)

        for skill in matched_skills:

            if y < 60:

                pdf.showPage()

                y = height - 50

                pdf.setFont("Helvetica", 11)

            pdf.drawString(
                60, y,
                "- " + skill
            )

            y -= 20

        y -= 20

        pdf.setFont("Helvetica-Bold", 13)

        pdf.drawString(
            50, y,
            "Skills to Develop:"
        )

        y -= 25

        pdf.setFont("Helvetica", 11)

        for skill in missing_skills:

            if y < 60:

                pdf.showPage()

                y = height - 50

                pdf.setFont("Helvetica", 11)

            pdf.drawString(
                60, y,
                "- " + skill
            )

            y -= 20

        pdf.save()

        buffer.seek(0)

        return buffer.getvalue()


    pdf_file = create_pdf_report()

    st.download_button(
        label="📄 Download PDF Report",
        data=pdf_file,
        file_name="Resume_Analysis_Report.pdf",
        mime="application/pdf"
    )


# --------------------------------
# 9. FOOTER
# --------------------------------

st.divider()

st.caption(
    "AI Resume Analyzer | Built with Python, "
    "Pandas, Scikit-learn and Streamlit"
)
