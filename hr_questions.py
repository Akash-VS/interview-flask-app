import random

HR_QUESTIONS = [
    {
        "id": 1,
        "question": "Tell me about yourself.",
        "keywords": ["background", "education", "skills", "experience"]
    },
    {
        "id": 2,
        "question": "What are your strengths?",
        "keywords": ["strength", "skill", "confidence"]
    },
    {
        "id": 3,
        "question": "What are your weaknesses?",
        "keywords": ["weakness", "improve", "learning"]
    },
    {
        "id": 4,
        "question": "Why should we hire you?",
        "keywords": ["value", "company", "skills"]
    },
    {
        "id": 5,
        "question": "Where do you see yourself in 5 years?",
        "keywords": ["goal", "future", "growth"]
    },
    {
        "id": 6,
        "question": "How do you handle pressure?",
        "keywords": ["pressure", "stress", "manage"]
    },
    {
        "id": 7,
        "question": "Describe a challenge you faced and how you solved it.",
        "keywords": ["challenge", "solution", "learning"]
    },
    {
        "id": 8,
        "question": "Are you willing to learn new technologies?",
        "keywords": ["learn", "adapt", "technology"]
    }
]

def get_hr_questions(n=5):
    return random.sample(HR_QUESTIONS, n)
