# AI_Resume_Analyzer# AI Resume Analyzer 

An intelligent AI-powered resume analysis platform built using Python and Streamlit. It analyzes resumes, evaluates skills, calculates ATS compatibility scores, and recommends suitable job roles with personalized learning roadmaps.

##  Project Overview

AI Resume Analyzer helps students and job seekers understand how well their resumes match different job opportunities.

The application uses Natural Language Processing (NLP), TF-IDF vectorization, and Cosine Similarity to analyze resumes and identify suitable career opportunities.

##  Key Features

- **Resume Parsing:** Extracts relevant information from uploaded resumes.
- **ATS Score Analysis:** Evaluates resume compatibility.
- **Job Matching:** Matches resumes against 61 job roles across 14 sectors.
- **Skill Extraction:** Identifies technical skills and competencies.
- **Job Recommendations:** Suggests suitable career opportunities.
- **Learning Roadmap:** Generates personalized learning recommendations.
- **Interactive Visualizations:** Displays analysis using Plotly charts.
- **PDF Report Generation:** Generates downloadable resume analysis reports.

##  Technologies Used

| Category | Technology |
|---|---|
| Programming Language | Python |
| Frontend | Streamlit |
| NLP | TF-IDF |
| Similarity Algorithm | Cosine Similarity |
| Data Visualization | Plotly |
| Data Processing | Pandas |
| PDF Generation | Python PDF libraries |

## ⚙️ How It Works

1. Upload your resume in the application.
2. The system extracts resume text.
3. Text preprocessing and cleaning are performed.
4. Skills and important keywords are identified.
5. TF-IDF vectorization converts text into numerical representations.
6. Cosine Similarity compares the resume against job descriptions.
7. The application generates ATS scores and job recommendations.
8. A personalized learning roadmap and PDF report are generated.

##  Project Structure

```text
AI_Resume_Analyzer/
│
├── app.py
├── resume_parser.py
├── text_cleaner.py
├── skill_extractor.py
├── job_matcher.py
├── ats_score.py
├── roadmap_generator.py
├── plotly_chart.py
├── pdf_generator.py
│
├── requirements.txt
└── README.md
```

##  Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/mohitgavhane/AI_Resume_Analyzer.git
```

### 2. Navigate to the project folder

```bash
cd AI_Resume_Analyzer
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the environment

Windows:

```powershell
venv\Scripts\activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the application

```bash
streamlit run app.py
```

##  Project Objectives

- Automate resume analysis.
- Improve understanding of ATS compatibility.
- Help job seekers identify suitable career opportunities.
- Provide personalized skill development recommendations.
- Apply NLP and machine learning techniques to a real-world problem.

##  Future Enhancements

- Integration with live job portals.
- Advanced AI-powered resume recommendations.
- Multiple resume template analysis.
- Improved semantic job matching.
- Interview preparation recommendations.

##  Developer

**Mohit Mahesh Gavhane**

B.Tech – Computer Science and Engineering (AI & Analytics)

GitHub: [@mohitgavhane](https://github.com/mohitgavhane)

---

 If you find this project useful, consider giving it a star!