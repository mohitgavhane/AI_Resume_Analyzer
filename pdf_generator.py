from reportlab.platypus import SimpleDocTemplate, Paragraph
from reportlab.lib.styles import getSampleStyleSheet


def generate_pdf(
    filename,
    resume_score,
    best_job,
    skills,
    missing_skills,
    recommendations,
):
    styles = getSampleStyleSheet()

    doc = SimpleDocTemplate(filename)

    story = []

    story.append(Paragraph("<b>AI Resume Analyzer Report</b>", styles["Title"]))
    story.append(Paragraph("<br/>", styles["Normal"]))

    story.append(
        Paragraph(f"<b>Resume Score:</b> {resume_score:.2f}%", styles["Normal"])
    )

    story.append(
        Paragraph(f"<b>Best Matching Role:</b> {best_job}", styles["Normal"])
    )

    story.append(Paragraph("<br/>", styles["Normal"]))

    story.append(
        Paragraph("<b>Detected Skills</b>", styles["Heading2"])
    )

    story.append(
        Paragraph(", ".join(skills), styles["Normal"])
    )

    story.append(Paragraph("<br/>", styles["Normal"]))

    story.append(
        Paragraph("<b>Missing Skills</b>", styles["Heading2"])
    )

    if missing_skills:
        story.append(
            Paragraph(", ".join(missing_skills), styles["Normal"])
        )
    else:
        story.append(
            Paragraph("No missing skills.", styles["Normal"])
        )

    story.append(Paragraph("<br/>", styles["Normal"]))

    story.append(
        Paragraph("<b>Job Recommendations</b>", styles["Heading2"])
    )

    for job, score in recommendations.items():
        story.append(
            Paragraph(f"{job}: {score:.2f}%", styles["Normal"])
        )

    doc.build(story)