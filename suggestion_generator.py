def generate_suggestions(resume_score, skills, missing_skills):
    suggestions = []

    if resume_score < 40:
        suggestions.append("Add more technical skills related to your target job.")
        suggestions.append("Include at least 2–3 personal or academic projects.")
        suggestions.append("Mention internships or practical experience.")
        suggestions.append("Add relevant certifications.")
        suggestions.append("Keep your resume to one page with clear formatting.")

    elif resume_score < 70:
        suggestions.append("Improve project descriptions with measurable achievements.")
        suggestions.append("Add GitHub and LinkedIn profile links.")
        suggestions.append("Include more industry-relevant skills.")
        suggestions.append("Mention tools and technologies you have used.")

    else:
        suggestions.append("Your resume is strong.")
        suggestions.append("Keep updating it with new projects and certifications.")

    if missing_skills:
        suggestions.append(
            "Learn these important skills: " + ", ".join(missing_skills[:5])
        )

    return suggestions