"""Compare resume skills against job role requirements."""

from job_roles import JOB_ROLES, ELIGIBILITY_THRESHOLD


def normalize(skill):
    return skill.lower().strip()


def analyze_skills(resume_skills, job_role):
    if job_role not in JOB_ROLES:
        raise ValueError(f"Unknown job role: {job_role}")

    role_data = JOB_ROLES[job_role]
    required = role_data["required_skills"]
    optional = role_data.get("optional_skills", [])
    recommendations_map = role_data.get("recommendations", {})

    resume_normalized = {normalize(s) for s in resume_skills}

    matched_required = []
    missing_required = []
    for skill in required:
        if normalize(skill) in resume_normalized:
            matched_required.append(skill)
        else:
            missing_required.append(skill)

    matched_optional = []
    for skill in optional:
        if normalize(skill) in resume_normalized:
            matched_optional.append(skill)

    total_required = len(required)
    match_count = len(matched_required)
    match_percentage = round((match_count / total_required) * 100, 1) if total_required else 0

    is_eligible = match_percentage >= ELIGIBILITY_THRESHOLD

    learning_recommendations = []
    for skill in missing_required:
        rec = recommendations_map.get(
            normalize(skill),
            f"Learn {skill} through online courses and hands-on projects.",
        )
        learning_recommendations.append({"skill": skill, "recommendation": rec})

    if is_eligible:
        eligibility_message = (
            f"You are ELIGIBLE for the {job_role} role! "
            f"You match {match_percentage}% of required skills."
        )
    else:
        eligibility_message = (
            f"You are NOT YET ELIGIBLE for the {job_role} role. "
            f"You match {match_percentage}% of required skills "
            f"(minimum {ELIGIBILITY_THRESHOLD}% needed)."
        )

    return {
        "job_role": job_role,
        "resume_skills": resume_skills,
        "matched_required": matched_required,
        "missing_required": missing_required,
        "matched_optional": matched_optional,
        "match_percentage": match_percentage,
        "is_eligible": is_eligible,
        "eligibility_message": eligibility_message,
        "learning_recommendations": learning_recommendations,
        "total_required": total_required,
        "matched_count": match_count,
    }
