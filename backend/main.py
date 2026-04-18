from fastapi import FastAPI
from backend.services.question_service import generate_quiz
from backend.services.submit_service import submit_quiz
from backend.services.dashboard_service import get_dashboard_data
from backend.models.schema import QuizRequest, SubmitQuizRequest
from backend.services.interview_service import start_interview, submit_interview_answer
from backend.models.schema import InterviewStartRequest, InterviewAnswerRequest

app = FastAPI()


@app.post("/generate-questions")
def generate_questions(data: QuizRequest):
    return generate_quiz(data.subject, data.topic, data.level)


@app.post("/submit-quiz")
def submit_quiz_api(data: SubmitQuizRequest):
    questions = [q.dict() for q in data.questions]
    answers = data.answers

    return submit_quiz(
        data.subject,
        data.topic,
        data.level,
        questions,
        answers
    )

@app.get("/dashboard")
def dashboard():
    return get_dashboard_data()

@app.post("/start-interview")
def start_interview_api(data: InterviewStartRequest):
    return start_interview(data.role, data.level, data.total_questions)


@app.post("/submit-interview-answer")
def submit_interview_answer_api(data: InterviewAnswerRequest):
    return submit_interview_answer(data.session_id, data.answer)