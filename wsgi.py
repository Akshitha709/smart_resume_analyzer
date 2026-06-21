# Replace YOURUSERNAME with your PythonAnywhere username (example: akshitha)
import sys
import os

project_home = "/home/YOURUSERNAME/smart_resume_analyzer"
if project_home not in sys.path:
    sys.path.insert(0, project_home)

os.chdir(project_home)
os.environ.setdefault("FLASK_DEBUG", "false")
os.environ.setdefault("SECRET_KEY", "smart-resume-analyzer-production-key")

from app import app as application
