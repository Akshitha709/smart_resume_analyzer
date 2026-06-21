import os
import uuid
from werkzeug.utils import secure_filename

from flask import Flask, render_template, request, redirect, url_for, flash

from database import init_db, save_analysis, get_recent_analyses
from resume_parser import extract_text, extract_skills
from skill_analyzer import analyze_skills
from job_roles import JOB_ROLES

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY", "smart-resume-analyzer-dev-key")

UPLOAD_FOLDER = os.path.join(os.path.dirname(__file__), "uploads")
ALLOWED_EXTENSIONS = {"pdf", "docx"}
MAX_FILE_SIZE = 5 * 1024 * 1024  # 5 MB

os.makedirs(UPLOAD_FOLDER, exist_ok=True)
init_db()


def allowed_file(filename):
    return "." in filename and filename.rsplit(".", 1)[1].lower() in ALLOWED_EXTENSIONS


@app.route("/")
def home():
    recent = get_recent_analyses(5)
    return render_template(
        "index.html",
        job_roles=list(JOB_ROLES.keys()),
        recent_analyses=recent,
    )


@app.route("/analyze", methods=["POST"])
def analyze():
    if "resume" not in request.files:
        flash("No resume file selected.", "danger")
        return redirect(url_for("home"))

    file = request.files["resume"]
    job_role = request.form.get("job_role", "")

    if file.filename == "":
        flash("Please select a resume file.", "danger")
        return redirect(url_for("home"))

    if job_role not in JOB_ROLES:
        flash("Please select a valid job role.", "danger")
        return redirect(url_for("home"))

    if not allowed_file(file.filename):
        flash("Invalid file type. Only PDF and DOCX files are allowed.", "danger")
        return redirect(url_for("home"))

    file.seek(0, os.SEEK_END)
    if file.tell() > MAX_FILE_SIZE:
        flash("File too large. Maximum size is 5 MB.", "danger")
        return redirect(url_for("home"))
    file.seek(0)

    original_name = secure_filename(file.filename)
    ext = original_name.rsplit(".", 1)[1].lower()
    saved_name = f"{uuid.uuid4().hex}.{ext}"
    filepath = os.path.join(UPLOAD_FOLDER, saved_name)

    try:
        file.save(filepath)
        text = extract_text(filepath)
        if not text.strip():
            flash("Could not extract text from resume. Try a different file.", "warning")
            return redirect(url_for("home"))

        skills = extract_skills(text)
        result = analyze_skills(skills, job_role)
        save_analysis(original_name, job_role, result)

        return render_template("results.html", result=result, filename=original_name)

    except Exception as e:
        flash(f"Error processing resume: {str(e)}", "danger")
        return redirect(url_for("home"))
    finally:
        if os.path.exists(filepath):
            os.remove(filepath)


@app.route("/history")
def history():
    analyses = get_recent_analyses(20)
    return render_template("history.html", analyses=analyses)


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    debug = os.environ.get("FLASK_DEBUG", "true").lower() == "true"
    app.run(debug=debug, host="0.0.0.0", port=port)
