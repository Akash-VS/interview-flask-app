from flask import Flask, render_template, request, redirect, url_for, session
from werkzeug.utils import secure_filename
import os
import json
from technical_questions import (
    get_random_technical_questions,
    evaluate_answer
)
from hr_questions import get_hr_questions



from backend.resume_parser import extract_resume_text
from backend.resume_cleaner import clean_text
from backend.round1_screening import round1_result
from backend.round2_aptitude import get_random_questions

# --------------------------------------------------
# APP CONFIG
# --------------------------------------------------

app = Flask(__name__)
app.secret_key = "polarmind-secret-key"

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
QUESTIONS_FILE = os.path.join(BASE_DIR, "aptitude_questions.json")

app.config["UPLOAD_FOLDER"] = "static/uploads"
ALLOWED_EXTENSIONS = {"pdf", "docx"}

os.makedirs(app.config["UPLOAD_FOLDER"], exist_ok=True)

# --------------------------------------------------
# HELPERS
# --------------------------------------------------

def allowed_file(filename):
    return "." in filename and filename.rsplit(".", 1)[1].lower() in ALLOWED_EXTENSIONS

# --------------------------------------------------
# HOME + AUTH
# --------------------------------------------------

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        return redirect(url_for("login"))
    return render_template("register.html")

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        return redirect(url_for("upload"))
    return render_template("login.html")

# --------------------------------------------------
# ROUND 1: RESUME SCREENING
# --------------------------------------------------

@app.route("/upload", methods=["GET", "POST"])
def upload():
    if request.method == "POST":
        resume = request.files.get("resume")
        domain = request.form.get("domain")

        if resume and allowed_file(resume.filename):
            filename = secure_filename(resume.filename)
            path = os.path.join(app.config["UPLOAD_FOLDER"], filename)
            resume.save(path)

            raw = extract_resume_text(path)
            cleaned = clean_text(raw)
            result = round1_result(cleaned)

            return render_template(
                "round1_result.html",
                result=result,
                domain=domain
            )

    return render_template("upload.html")

# --------------------------------------------------
# ROUND 2: APTITUDE TEST
# --------------------------------------------------

@app.route("/round2")
def round2():
    questions = get_random_questions(10)

    # Store asked question IDs
    session["round2_qids"] = [q["id"] for q in questions]

    return render_template("round2.html", questions=questions)

@app.route("/round2_submit", methods=["POST"])
def round2_submit():
    with open(QUESTIONS_FILE, "r", encoding="utf-8") as f:
        all_questions = json.load(f)

    asked_qids = session.get("round2_qids", [])

    score = 0
    total = len(asked_qids)

    for q in all_questions:
        if q["id"] in asked_qids:
            user_ans = request.form.get(f"q_{q['id']}")
            if user_ans == q["answer"]:
                score += 1

    return render_template(
        "round2_result.html",
        score=score,
        total=total,
        pass_mark=5
    )

# --------------------------------------------------
# ROUND 3: GROUP DISCUSSION (SIMULATED)
# --------------------------------------------------

gd_log = []

@app.route("/gd")
def gd():
    global gd_log
    gd_log = []   # reset discussion
    return render_template("gd.html")
import random

@app.route("/gd_message", methods=["POST"])
def gd_message():
    global gd_log
    data = request.json
    user_text = data["text"]

    # ---------------------------
    # STORE USER MESSAGE
    # ---------------------------
    gd_log.append({
        "role": "User",
        "text": user_text
    })

    # ---------------------------
    # PARTICIPANT REPLIES (RANDOM)
    # ---------------------------

    p1_replies = [
        "I partially agree. Continuous upskilling is very important.",
        "That’s a valid concern, but adaptation is key.",
        "Yes, but humans will still play a major role."
    ]

    p2_replies = [
        "AI will definitely create new job roles.",
        "We’ve seen similar changes during the IT revolution.",
        "Automation increases efficiency but needs human oversight."
    ]

    hr_questions = [
        "Can someone give a real-world example?",
        "How can students prepare for this change?",
        "What skills do you think will be most important?",
        "Does anyone disagree with this point?"
    ]

    gd_log.append({
        "role": "Participant 1",
        "text": random.choice(p1_replies)
    })

    gd_log.append({
        "role": "Participant 2",
        "text": random.choice(p2_replies)
    })

    # ---------------------------
    # AI HR CONTEXT AWARE LOGIC
    # ---------------------------

    if "job" in user_text.lower():
        hr_text = "Job displacement is a concern. How can society handle this transition?"
    elif "skill" in user_text.lower():
        hr_text = "Good point on skills. Which skills should students focus on?"
    elif "future" in user_text.lower():
        hr_text = "Interesting view on the future. Can you expand on that?"
    else:
        hr_text = random.choice(hr_questions)

    # ---------------------------
    # END-OF-GD CONDITION (IMPORTANT)
    # ---------------------------

    user_message_count = len([m for m in gd_log if m["role"] == "User"])

    if user_message_count >= 4:
        hr_text = "We are nearing the end. Please summarize your stance in one point."

    # ---------------------------
    # ADD AI HR MESSAGE
    # ---------------------------

    gd_log.append({
        "role": "AI HR",
        "text": hr_text
    })

    return {"status": "ok"}



@app.route("/gd_fetch")
def gd_fetch():
    return {"messages": gd_log}

@app.route("/gd_feedback")
def gd_feedback():
    global gd_log

    user_msgs = [m["text"] for m in gd_log if m["role"] == "User"]

    total_msgs = len(user_msgs)
    total_words = sum(len(msg.split()) for msg in user_msgs)

    participation = "High" if total_msgs >= 3 else "Low"
    clarity = "Good" if total_words >= 40 else "Needs Improvement"
    confidence = "Good" if total_msgs >= 2 else "Low"

    verdict = "Selected" if participation == "High" else "Needs Improvement"

    feedback = {
        "participation": participation,
        "clarity": clarity,
        "confidence": confidence,
        "verdict": verdict
    }

    return render_template("gd_feedback.html", feedback=feedback)
# --------------------------------------------------
# ROUND 4: TECHNICAL INTERVIEW
# --------------------------------------------------


# --------------------------------------------------
@app.route("/technical")
def technical():
    session["tech_questions"] = get_random_technical_questions(5)
    session["tech_index"] = 0
    session["tech_score"] = 0

    return render_template(
        "technical.html",
        questions=session["tech_questions"]
    )

@app.route("/tech_message", methods=["POST"])
def tech_message():
    data = request.json
    user_answer = data.get("text", "")

    questions = session.get("tech_questions", [])
    index = session.get("tech_index", 0)

    if index >= len(questions):
        return {
            "end": True,
            "ai_text": "Technical interview completed.",
            "q_no": len(questions),
            "total": len(questions)
        }

    current_q = questions[index]

    # Evaluate answer
    score = evaluate_answer(user_answer, current_q["keywords"])
    if score >= 2:
        session["tech_score"] += 1

    session["tech_index"] += 1
    next_index = session["tech_index"]

    if next_index >= len(questions):
        return {
            "end": True,
            "ai_text": "Thank you. You have completed the technical interview.",
            "q_no": len(questions),
            "total": len(questions)
        }

    return {
        "end": False,
        "ai_text": questions[next_index]["question"],
        "q_no": next_index + 1,
        "total": len(questions)
    }


@app.route("/round4_result")
def round4_result():
    score = session.get("tech_score", 0)
    total = len(session.get("tech_questions", []))

    return render_template(
        "round4_result.html",
        score=score,
        total=total
    )
    # --------------------------------------------------
# ROUND 5: HR INTERVIEW
# --------------------------------------------------



@app.route("/hr")
def hr_interview():
    questions = get_hr_questions(6)
    session["hr_questions"] = questions
    session["hr_index"] = 0
    session["hr_score"] = 0

    return render_template("hr_interview.html", question=questions[0]["question"])
@app.route("/hr_message", methods=["POST"])
def hr_message():
    data = request.json
    user_answer = data.get("text", "").lower()

    questions = session.get("hr_questions", [])
    index = session.get("hr_index", 0)

    current_q = questions[index]
    keywords = current_q["keywords"]

    score = 0
    for kw in keywords:
        if kw in user_answer:
            score += 1

    if score >= 2:
        session["hr_score"] += 1

    index += 1
    session["hr_index"] = index

    if index >= len(questions):
        return {
            "end": True,
            "ai_text": "Thank you. The HR interview is complete."
        }

    return {
        "end": False,
        "ai_text": questions[index]["question"]
    }

@app.route("/hr_result")
def hr_result():
    score = session.get("hr_score", 0)
    total = len(session.get("hr_questions", []))

    verdict = "Selected" if score >= total * 0.6 else "Needs Improvement"

    feedback = {
        "communication": "Good" if score >= total * 0.5 else "Average",
        "confidence": "Good" if score >= total * 0.6 else "Low",
        "attitude": "Positive",
        "verdict": verdict
    }

    return render_template(
        "hr_result.html",
        score=score,
        total=total,
        feedback=feedback
    )

    



# --------------------------------------------------
# RUN SERVER
# --------------------------------------------------

#if __name__ == "__main__":
 #   app.run(debug=True)
