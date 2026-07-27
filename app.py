import streamlit as st
from resume_parser import extract_text
from text_cleaner import clean_text
from skill_extractor import extract_skills
from job_matcher import recommend_jobs, calculate_resume_score, JOB_ROLES
from roadmap_generator import generate_learning_roadmap
from plotly_chart import display_job_chart
from pdf_generator import generate_pdf
from suggestion_generator import generate_suggestions
from ats_score import calculate_ats_score

st.set_page_config(
    page_title="AI Resume Analyzer",
    page_icon="📄",
    layout="wide"
)

st.title("📄 AI Resume Analyzer")

uploaded_file = st.file_uploader(
    "Upload your Resume (PDF or DOCX)",
    type=["pdf", "docx"]
)

if uploaded_file:

    text = extract_text(uploaded_file)
    cleaned_text = clean_text(text)
    skills = extract_skills(cleaned_text)

    recommendations = recommend_jobs(skills)

    resume_score = calculate_resume_score(recommendations)
    ats_score = calculate_ats_score(resume_score, skills)

    st.success("✅ Resume uploaded successfully!")

    col1, col2 = st.columns(2)

    with col1:
        st.metric("Resume Score", f"{resume_score:.2f}%")

    with col2:
        st.metric("ATS Score", f"{ats_score:.2f}%")

    st.divider()

    st.subheader("📄 Original Resume")
    st.text_area("Resume", text, height=200)

    st.subheader("🧹 Cleaned Resume")
    st.text_area("Processed Resume", cleaned_text, height=200)

    st.subheader("🧠 Detected Skills")

    if skills:
        st.write(", ".join(skills))
    else:
        st.warning("No skills detected.")

    st.divider()

    st.subheader("🎯 Job Recommendations")

    if recommendations:

        for job, score in recommendations.items():
            st.write(f"### {job}")
            st.progress(int(score))
            st.write(f"{score:.2f}% Match")

        display_job_chart(recommendations)

        best_job = max(recommendations, key=recommendations.get)

        required_skills = JOB_ROLES[best_job].split()

        user_skills = [s.lower() for s in skills]

        matched_skills = [
            s.title()
            for s in required_skills
            if s.lower() in user_skills
        ]

        missing_skills = [
            s.title()
            for s in required_skills
            if s.lower() not in user_skills
        ]

        st.divider()

        st.subheader("🏆 Best Matching Role")
        st.success(best_job)

        c1, c2 = st.columns(2)

        with c1:
            st.subheader("✅ Skills You Have")

            if matched_skills:
                for skill in matched_skills:
                    st.success(skill)
            else:
                st.info("No matching skills")

        with c2:
            st.subheader("❌ Missing Skills")

            if missing_skills:
                for skill in missing_skills:
                    st.error(skill)
            else:
                st.success("No missing skills")

        st.divider()

        st.subheader("📚 Learning Roadmap")

        roadmap = generate_learning_roadmap(missing_skills)

        for item in roadmap:
            st.markdown(f"- {item}")

        pdf_file = "Resume_Analysis_Report.pdf"

        generate_pdf(
            pdf_file,
            resume_score,
            best_job,
            skills,
            missing_skills,
            recommendations
        )

        with open(pdf_file, "rb") as f:
            st.download_button(
                "📄 Download Report",
                f.read(),
                file_name="Resume_Analysis_Report.pdf",
                mime="application/pdf"
            )

        st.divider()

        st.subheader("🤖 AI Resume Suggestions")

        suggestions = generate_suggestions(
            resume_score,
            skills,
            missing_skills
        )

        for suggestion in suggestions:
            st.info("💡 " + suggestion)