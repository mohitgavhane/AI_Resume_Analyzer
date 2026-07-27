ROADMAP = {
    "python": "Complete Python Programming (Coursera / freeCodeCamp)",
    "machine": "Learn Machine Learning with Scikit-learn",
    "learning": "Study Supervised & Unsupervised Learning",
    "tensorflow": "TensorFlow Developer Course",
    "pytorch": "PyTorch for Deep Learning",
    "docker": "Docker Essentials",
    "kubernetes": "Kubernetes Basics",
    "aws": "AWS Cloud Practitioner",
    "sql": "SQL for Data Analysis",
    "excel": "Advanced Microsoft Excel",
    "power": "Power BI Dashboard Course",
    "bi": "Power BI Dashboard Course",
    "react": "React Complete Guide",
    "node.js": "Node.js Backend Development",
    "django": "Django Web Development",
    "flask": "Flask Crash Course",
    "fastapi": "FastAPI REST API Development",
    "mysql": "MySQL Database Course",
    "postgresql": "PostgreSQL Database Course",
    "git": "Git & GitHub Masterclass",
    "github": "GitHub Version Control",
    "linux": "Linux Command Line Basics",
    "html": "HTML & CSS Bootcamp",
    "css": "CSS Flexbox & Grid",
    "javascript": "Modern JavaScript (ES6+)",
    "pandas": "Pandas for Data Analysis",
    "numpy": "NumPy Fundamentals"
}


def generate_learning_roadmap(missing_skills):
    roadmap = []

    for skill in missing_skills:
        key = skill.lower()

        if key in ROADMAP:
            roadmap.append((skill, ROADMAP[key]))
        else:
            roadmap.append((skill, f"Learn {skill} from a trusted online course"))

    return roadmap