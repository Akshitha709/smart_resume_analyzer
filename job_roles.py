"""Job role definitions with required skills and learning recommendations."""

JOB_ROLES = {
    "Java Developer": {
        "required_skills": [
            "java", "spring", "spring boot", "sql", "mysql", "git",
            "rest api", "oop", "maven", "gradle", "junit", "hibernate",
        ],
        "optional_skills": [
            "microservices", "docker", "kubernetes", "aws", "kafka",
            "redis", "mongodb", "agile", "jenkins",
        ],
        "recommendations": {
            "java": "Complete Java fundamentals on Oracle docs or Codecademy.",
            "spring": "Build a REST API with Spring Boot (freeCodeCamp tutorial).",
            "spring boot": "Create a CRUD project using Spring Boot + MySQL.",
            "sql": "Practice SQL on HackerRank or SQLBolt.",
            "mysql": "Set up a local MySQL database and write queries.",
            "git": "Learn Git basics on GitHub Learning Lab.",
            "rest api": "Build and test APIs using Postman.",
            "oop": "Study OOP concepts: inheritance, polymorphism, encapsulation.",
            "maven": "Create a Maven project and manage dependencies.",
            "junit": "Write unit tests for your Java classes.",
            "hibernate": "Integrate Hibernate ORM with Spring Boot.",
            "microservices": "Learn microservices architecture with Spring Cloud.",
            "docker": "Containerize your Java app with Docker.",
        },
    },
    "Python Developer": {
        "required_skills": [
            "python", "django", "flask", "sql", "git", "rest api",
            "oop", "pandas", "numpy", "pytest", "virtualenv",
        ],
        "optional_skills": [
            "fastapi", "docker", "aws", "celery", "redis", "mongodb",
            "postgresql", "linux", "ci/cd",
        ],
        "recommendations": {
            "python": "Complete Python basics on Python.org or freeCodeCamp.",
            "django": "Build a blog app with Django official tutorial.",
            "flask": "Create a REST API using Flask.",
            "sql": "Practice SQL queries on LeetCode or HackerRank.",
            "git": "Learn version control with Git and GitHub.",
            "rest api": "Design RESTful APIs and test with Postman.",
            "pandas": "Analyze datasets using Pandas on Kaggle.",
            "numpy": "Learn NumPy for numerical computing.",
            "pytest": "Write unit tests using pytest.",
            "fastapi": "Build a modern API with FastAPI.",
            "docker": "Dockerize your Python application.",
        },
    },
    "Data Analyst": {
        "required_skills": [
            "python", "sql", "excel", "pandas", "numpy", "matplotlib",
            "statistics", "data visualization", "power bi", "tableau",
        ],
        "optional_skills": [
            "r", "spark", "machine learning", "jupyter", "etl",
            "google analytics", "looker", "scikit-learn",
        ],
        "recommendations": {
            "python": "Learn Python for data analysis on DataCamp or Coursera.",
            "sql": "Master SQL joins and aggregations on Mode Analytics.",
            "excel": "Practice pivot tables and VLOOKUP in Excel.",
            "pandas": "Clean and transform data with Pandas.",
            "numpy": "Use NumPy for statistical computations.",
            "matplotlib": "Create charts and graphs with Matplotlib.",
            "statistics": "Study descriptive and inferential statistics.",
            "data visualization": "Build dashboards with Plotly or Seaborn.",
            "power bi": "Create interactive reports in Power BI Desktop.",
            "tableau": "Complete Tableau Public tutorials.",
            "machine learning": "Start with scikit-learn basics.",
        },
    },
    "Web Developer": {
        "required_skills": [
            "html", "css", "javascript", "react", "node.js", "git",
            "responsive design", "rest api", "bootstrap", "typescript",
        ],
        "optional_skills": [
            "vue.js", "angular", "mongodb", "express", "webpack",
            "figma", "seo", "graphql", "next.js",
        ],
        "recommendations": {
            "html": "Build semantic HTML pages on freeCodeCamp.",
            "css": "Practice Flexbox and Grid on CSS-Tricks.",
            "javascript": "Complete JavaScript fundamentals on MDN.",
            "react": "Build a React app following the official docs.",
            "node.js": "Create a backend server with Express.js.",
            "git": "Use Git for version control on all projects.",
            "responsive design": "Make mobile-friendly layouts with media queries.",
            "bootstrap": "Use Bootstrap 5 for rapid UI development.",
            "typescript": "Add TypeScript to a React project.",
            "vue.js": "Try Vue.js official guide for an alternative framework.",
        },
    },
    "Machine Learning Engineer": {
        "required_skills": [
            "python", "machine learning", "deep learning", "tensorflow",
            "pytorch", "scikit-learn", "pandas", "numpy", "statistics",
            "sql", "git",
        ],
        "optional_skills": [
            "nlp", "computer vision", "mlops", "docker", "kubernetes",
            "aws", "spark", "keras", "data visualization",
        ],
        "recommendations": {
            "python": "Strengthen Python for ML on Kaggle Learn.",
            "machine learning": "Take Andrew Ng's ML course on Coursera.",
            "deep learning": "Study neural networks with fast.ai or deeplearning.ai.",
            "tensorflow": "Build models with TensorFlow tutorials.",
            "pytorch": "Follow PyTorch official tutorials.",
            "scikit-learn": "Practice ML algorithms with scikit-learn.",
            "statistics": "Review probability and linear algebra basics.",
            "nlp": "Explore NLP with Hugging Face transformers.",
            "computer vision": "Build image classifiers with CNNs.",
            "mlops": "Learn model deployment with MLflow or Kubeflow.",
        },
    },
    "DevOps Engineer": {
        "required_skills": [
            "linux", "docker", "kubernetes", "aws", "git", "ci/cd",
            "jenkins", "terraform", "ansible", "python", "bash",
        ],
        "optional_skills": [
            "azure", "gcp", "prometheus", "grafana", "nginx",
            "helm", "argocd", "cloudformation",
        ],
        "recommendations": {
            "linux": "Practice Linux commands on OverTheWire Bandit.",
            "docker": "Complete Docker getting started guide.",
            "kubernetes": "Take Kubernetes basics on KodeKloud or CKA prep.",
            "aws": "Earn AWS Cloud Practitioner certification.",
            "ci/cd": "Set up GitHub Actions or Jenkins pipelines.",
            "jenkins": "Configure automated build pipelines.",
            "terraform": "Manage infrastructure as code with Terraform.",
            "ansible": "Automate server configuration with Ansible.",
            "bash": "Write shell scripts for automation tasks.",
        },
    },
}

ELIGIBILITY_THRESHOLD = 60
