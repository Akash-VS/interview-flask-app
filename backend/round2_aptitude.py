import os
import json
import random
from flask import session

def get_random_questions(n=10):
    # project root directory (where app.py exists)
    BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

    FILE_PATH = os.path.join(BASE_DIR, "aptitude_questions.json")

    with open(FILE_PATH, "r", encoding="utf-8") as f:
        questions = json.load(f)

    selected = random.sample(questions, n)

    # store asked question IDs in session
    session["round2_qids"] = [q["id"] for q in selected]

    return selected


