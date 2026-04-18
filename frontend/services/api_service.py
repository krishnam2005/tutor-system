import requests

BASE_URL = "http://127.0.0.1:8000"


def generate_questions(subject, topic, level):
    response = requests.post(
        f"{BASE_URL}/generate-questions",
        json={
            "subject": subject,
            "topic": topic,
            "level": level
        }
    )
    return response.json()


def submit_quiz(subject, topic, level, questions, answers):
    response = requests.post(
        f"{BASE_URL}/submit-quiz",
        json={
            "subject": subject,
            "topic": topic,
            "level": level,
            "questions": questions,
            "answers": answers
        }
    )
    return response.json()

def get_dashboard():
    response = requests.get(f"{BASE_URL}/dashboard")
    return response.json()

def start_interview(role, level, total_questions=3):
    response = requests.post(
        f"{BASE_URL}/start-interview",
        json={
            "role": role,
            "level": level,
            "total_questions": total_questions
        }
    )
    return response.json()


def submit_interview_answer(session_id, answer):
    response = requests.post(
        f"{BASE_URL}/submit-interview-answer",
        json={
            "session_id": session_id,
            "answer": answer
        }
    )
    return response.json()