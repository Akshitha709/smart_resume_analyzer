"""Extract text from resume files and identify skills."""

import re
import pdfplumber
from docx import Document


SKILL_KEYWORDS = {
    "java": "Java",
    "spring boot": "Spring Boot",
    "spring": "Spring",
    "hibernate": "Hibernate",
    "junit": "JUnit",
    "maven": "Maven",
    "gradle": "Gradle",
    "python": "Python",
    "django": "Django",
    "flask": "Flask",
    "fastapi": "FastAPI",
    "pandas": "Pandas",
    "numpy": "NumPy",
    "matplotlib": "Matplotlib",
    "scikit-learn": "Scikit-learn",
    "sklearn": "Scikit-learn",
    "tensorflow": "TensorFlow",
    "pytorch": "PyTorch",
    "keras": "Keras",
    "machine learning": "Machine Learning",
    "deep learning": "Deep Learning",
    "nlp": "NLP",
    "computer vision": "Computer Vision",
    "html": "HTML",
    "css": "CSS",
    "javascript": "JavaScript",
    "typescript": "TypeScript",
    "react": "React",
    "angular": "Angular",
    "vue.js": "Vue.js",
    "vue": "Vue.js",
    "node.js": "Node.js",
    "nodejs": "Node.js",
    "express": "Express",
    "next.js": "Next.js",
    "bootstrap": "Bootstrap",
    "sql": "SQL",
    "mysql": "MySQL",
    "postgresql": "PostgreSQL",
    "postgres": "PostgreSQL",
    "mongodb": "MongoDB",
    "redis": "Redis",
    "git": "Git",
    "github": "GitHub",
    "docker": "Docker",
    "kubernetes": "Kubernetes",
    "k8s": "Kubernetes",
    "aws": "AWS",
    "azure": "Azure",
    "gcp": "GCP",
    "linux": "Linux",
    "bash": "Bash",
    "jenkins": "Jenkins",
    "terraform": "Terraform",
    "ansible": "Ansible",
    "ci/cd": "CI/CD",
    "cicd": "CI/CD",
    "rest api": "REST API",
    "restful": "REST API",
    "graphql": "GraphQL",
    "microservices": "Microservices",
    "oop": "OOP",
    "agile": "Agile",
    "scrum": "Scrum",
    "excel": "Excel",
    "power bi": "Power BI",
    "tableau": "Tableau",
    "statistics": "Statistics",
    "data visualization": "Data Visualization",
    "data analysis": "Data Analysis",
    "etl": "ETL",
    "spark": "Spark",
    "jupyter": "Jupyter",
    "pytest": "Pytest",
    "virtualenv": "Virtualenv",
    "celery": "Celery",
    "mlops": "MLOps",
    "responsive design": "Responsive Design",
    "seo": "SEO",
    "figma": "Figma",
    "webpack": "Webpack",
    "helm": "Helm",
    "prometheus": "Prometheus",
    "grafana": "Grafana",
    "nginx": "Nginx",
    "kafka": "Kafka",
    "looker": "Looker",
    "google analytics": "Google Analytics",
    "r programming": "R",
    " r ": "R",
}


def extract_text_from_pdf(filepath):
    text_parts = []
    with pdfplumber.open(filepath) as pdf:
        for page in pdf.pages:
            page_text = page.extract_text()
            if page_text:
                text_parts.append(page_text)
    return "\n".join(text_parts)


def extract_text_from_docx(filepath):
    doc = Document(filepath)
    return "\n".join(para.text for para in doc.paragraphs if para.text.strip())


def extract_text(filepath):
    lower_path = filepath.lower()
    if lower_path.endswith(".pdf"):
        return extract_text_from_pdf(filepath)
    if lower_path.endswith(".docx"):
        return extract_text_from_docx(filepath)
    raise ValueError("Unsupported file format. Please upload PDF or DOCX.")


def extract_skills(text):
    normalized_text = " " + text.lower() + " "
    found_skills = []

    for keyword in sorted(SKILL_KEYWORDS.keys(), key=len, reverse=True):
        pattern = r"(?<![a-z0-9])" + re.escape(keyword) + r"(?![a-z0-9])"
        if re.search(pattern, normalized_text):
            skill_name = SKILL_KEYWORDS[keyword]
            if skill_name not in found_skills:
                found_skills.append(skill_name)

    return found_skills
