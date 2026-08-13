# 📄 AI Resume Screening & Job Recommendation System

An AI & Data Science based application that analyzes resumes, extracts candidate information and technical skills, compares resumes with job requirements, recommends suitable jobs, identifies skill gaps, and provides resume improvement suggestions.

The application is developed using Python, Streamlit, Natural Language Processing (NLP), TF-IDF, and Machine Learning techniques.

---

## 🎯 Project Objective

The main objective of this project is to develop an intelligent resume screening system that can:

- Extract information from PDF resumes
- Detect technical skills
- Analyze candidate profiles
- Compare resumes with job descriptions
- Calculate job compatibility scores
- Recommend suitable jobs
- Identify missing skills
- Provide skill-gap analysis
- Suggest skills to learn
- Recommend projects for improving the resume
- Display results using an interactive dashboard

---

## ✨ Features

### 📄 Resume Analysis

The system extracts information from an uploaded PDF resume including:

- Candidate Name
- Email Address
- Phone Number
- Technical Skills
- Resume Text

---

### 🧠 Skill Detection

The application detects technical skills from resume content.

Example detected skills:

- Python
- Machine Learning
- Data Science
- Artificial Intelligence
- Data Analytics
- Database
- C

---

### 💼 AI Job Recommendation

The system compares the candidate's resume with available job opportunities and recommends the most suitable jobs.

Job matching uses two techniques:

1. Skill-based matching
2. TF-IDF NLP text similarity

---

## 🤖 AI Job Matching Formula

The final AI compatibility score is calculated using:

```text
Final AI Score =
(0.70 × Skill Match Score)
+
(0.30 × TF-IDF Similarity Score)
```

Where:

- Skill Match = 70%
- NLP Text Similarity = 30%

This allows the system to consider both technical skills and overall textual similarity between the resume and job description.

---

## 🔍 NLP and TF-IDF

TF-IDF (Term Frequency-Inverse Document Frequency) is used to convert resume text and job descriptions into numerical vectors.

Cosine Similarity is then used to measure similarity between the resume and each job description.

The jobs are ranked according to their final AI compatibility score.

---

## 📊 Skill Gap Analysis

The Skill Gap Analysis module compares candidate skills with the skills required for a selected job.

It displays:

- Skills the candidate already has
- Skills missing from the resume
- Skill Match Score
- NLP Similarity
- Final AI Compatibility Score
- Learning recommendations

Example:

```text
Target Job: Python Developer

Skills Available:
Python
Database

Skills Missing:
SQL
Git
```

---

## 🤖 AI Resume Improvement

The Resume Improvement module provides suggestions for improving the candidate's resume.

It identifies:

- Resume strengths
- Missing technical skills
- Learning recommendations
- Recommended projects
- Best target job
- AI compatibility score

---

## 📊 AI Resume Intelligence Dashboard

The dashboard provides a visual overview of the resume analysis.

It displays:

- Number of detected skills
- Number of available jobs
- Best job match
- Resume strength score
- Skill match score
- NLP similarity score
- Final AI score
- Candidate information
- Best job recommendation
- Job match charts
- Technical skill charts
- Top job recommendations

---

## ⭐ Resume Strength Score

The system calculates an overall Resume Strength Score based on factors such as:

- Technical Skills
- Education
- Certifications
- Job Compatibility

This helps candidates understand the overall strength of their resume.

---

## 🛠️ Technologies Used

### Programming Language

- Python

### Frontend

- Streamlit

### Data Processing

- Pandas
- NumPy

### Machine Learning / NLP

- Scikit-learn
- TF-IDF Vectorizer
- Cosine Similarity
- spaCy

### PDF Processing

- PyMuPDF

### Data Visualization

- Plotly

### Testing

- Pytest

---

## 📂 Project Structure

```text
AI_Resume_Project/
│
├── assets/
│
├── data/
│   └── jobs.csv
│
├── database/
│
├── tests/
│   └── test_app.py
│
├── utils/
│   ├── __init__.py
│   ├── job_matcher.py
│   ├── pdf_parser.py
│   ├── recommender.py
│   ├── resume_analyzer.py
│   ├── resume_parser.py
│   └── text_processor.py
│
├── app.py
├── README.md
├── requirements.txt
└── .gitignore
```

---

## 📊 Job Dataset

The project uses a CSV dataset located at:

```text
data/jobs.csv
```

The dataset contains information such as:

```text
job_id
job_title
company
description
required_skills
```

The current dataset contains 15 sample job roles including:

- Python Developer
- Data Analyst
- Machine Learning Engineer
- Data Scientist
- AI Engineer
- Backend Developer
- SQL Developer
- Data Science Intern
- NLP Engineer
- Software Developer
- Business Data Analyst
- ML Intern
- AI Data Analyst
- Junior Data Scientist
- Python Backend Intern

---

## 🖥️ Application Pages

The Streamlit application contains the following pages:

### 🏠 Home

Provides an introduction to the system and its features.

### 📊 Dashboard

Displays the complete AI resume analysis and visualizations.

### 📄 Resume Analysis

Extracts candidate information and technical skills from the uploaded resume.

### 💼 Job Recommendations

Ranks available jobs according to the candidate's resume.

### 📊 Skill Gap Analysis

Identifies skills that need improvement for a selected job.

### 🤖 AI Resume Improvement

Provides personalized resume improvement and learning recommendations.

---

## ⚙️ Installation

### 1. Clone or Download the Project

Open the project folder in VS Code.

### 2. Create Virtual Environment

```bash
python -m venv venv
```

### 3. Activate Virtual Environment

For Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## ▶️ Run the Application

Run:

```bash
streamlit run app.py
```

The application will start locally and can be opened in the browser.

The default Streamlit address is:

```text
http://localhost:8501
```

---

## 🧪 Testing

Automated testing is implemented using Pytest.

Run:

```bash
python -m pytest
```

Example successful result:

```text
collected 1 item

tests/test_app.py .                         [100%]

1 passed
```

---

## 📈 Example Result

For a sample resume, the system detected skills such as:

```text
Artificial Intelligence
C
Data Analytics
Data Science
Database
Machine Learning
Python
```

One example recommendation produced by the system was:

```text
Recommended Job:
Junior Data Scientist

Skill Match:
75%

NLP Similarity:
11.59%

Final AI Match:
55.98%

Matching Skills:
Data Science
Machine Learning
Python

Skill to Improve:
SQL
```

Results depend on the uploaded resume and the job dataset.

---

## 🔮 Future Enhancements

The project can be further improved by adding:

- Larger real-world job datasets
- Deep learning based resume-job matching
- Sentence Transformer embeddings
- Semantic similarity models
- Automatic job data collection
- Candidate ranking for recruiters
- Resume comparison
- User authentication
- Resume history
- Database integration
- Cloud deployment
- Advanced resume scoring
- Generative AI based resume suggestions

---

## 🎓 Applications

This project can be useful for:

- Students searching for internships
- Job seekers
- Placement departments
- Recruitment systems
- HR departments
- Career guidance platforms

---

## 📌 Conclusion

The AI Resume Screening & Job Recommendation System demonstrates how Natural Language Processing and Machine Learning techniques can be applied to resume analysis and job recommendation.

The system extracts candidate information, identifies technical skills, compares resumes with job requirements, calculates compatibility scores, recommends suitable jobs, identifies missing skills, and provides learning and resume improvement recommendations.

The project provides an interactive Streamlit interface that makes the resume screening and job recommendation process simple and understandable.

---

## 👩‍💻 Project Type

AI & Data Science Project

Technologies:

```text
Python
Streamlit
Pandas
Scikit-learn
TF-IDF
Cosine Similarity
NLP
PyMuPDF
Plotly
Pytest
```

---

## 📜 License

This project is developed for educational and academic purposes.