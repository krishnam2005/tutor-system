from pydantic import BaseModel
from typing import List


class QuizRequest(BaseModel):
    subject: str
    topic: str
    level: str


class Question(BaseModel):
    question: str
    correct_answer: str
    type: str
    explanation: str


class SubmitQuizRequest(BaseModel):
    subject: str
    topic: str
    level: str
    questions: List[Question]
    answers: List[str]

class InterviewStartRequest(BaseModel):
    role: str
    level: str
    total_questions: int = 3


class InterviewAnswerRequest(BaseModel):
    session_id: str
    answer: str