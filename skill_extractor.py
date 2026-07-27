# skill_extractor.py

SKILLS = [
    "python",
    "java",
    "c",
    "c++",
    "c#",
    "sql",
    "html",
    "css",
    "javascript",
    "typescript",
    "react",
    "angular",
    "vue",
    "node.js",
    "django",
    "flask",
    "fastapi",
    "mysql",
    "postgresql",
    "mongodb",
    "git",
    "github",
    "docker",
    "kubernetes",
    "aws",
    "azure",
    "gcp",
    "tensorflow",
    "pytorch",
    "machine learning",
    "deep learning",
    "data science",
    "numpy",
    "pandas",
    "opencv",
    "power bi",
    "excel"
]


def extract_skills(text):
    text = text.lower()
    detected = []

    for skill in SKILLS:
        if skill in text:
            detected.append(skill.title())

    return sorted(set(detected))