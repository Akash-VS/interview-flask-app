def detect_background(text):
    it_keywords = [
        "computer science", "cse", "information technology",
        "software engineering", "software"
    ]

    non_it_keywords = [
        "ece", "eee", "mechanical", "civil", "electronics"
    ]

    for word in it_keywords:
        if word in text:
            return "IT"

    for word in non_it_keywords:
        if word in text:
            return "Non-IT"

    return "Unknown"


def extract_skills(text):
    skills_db = [
        "python", "java", "c", "c++", "sql",
        "machine learning", "data science",
        "flask", "django", "html", "css", "javascript"
    ]

    found_skills = []
    for skill in skills_db:
        if skill in text:
            found_skills.append(skill)

    return found_skills


def check_experience(text):
    has_projects = "project" in text
    has_internship = "internship" in text or "intern" in text
    has_certification = "certificate" in text or "certification" in text

    return has_projects, has_internship, has_certification


def calculate_score(background, skills, projects, internship, certification):
    score = 0

    # Background relevance
    if background == "IT":
        score += 15
    elif background == "Non-IT":
        score += 8

    # Skills (max 30)
    score += min(len(skills) * 5, 30)

    # Projects
    if projects:
        score += 25

    # Internship
    if internship:
        score += 20

    # Certifications
    if certification:
        score += 10

    return score


def round1_result(cleaned_text):
    background = detect_background(cleaned_text)
    skills = extract_skills(cleaned_text)
    projects, internship, certification = check_experience(cleaned_text)

    score = calculate_score(
        background, skills, projects, internship, certification
    )

    if score >= 60:
        if background == "IT":
            status = "Shortlisted – Technical Track"
        else:
            status = "Shortlisted – Entry-Level IT Track"
    else:
        status = "Not Shortlisted"

    return {
        "score": score,
        "background": background,
        "skills": skills,
        "status": status
    }
