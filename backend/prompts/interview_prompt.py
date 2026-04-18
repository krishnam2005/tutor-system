def build_interview_question_prompt(role, level, previous_questions=None):
    previous_questions = previous_questions or []

    return f"""
You are an expert technical interviewer.

TASK:
Generate exactly 1 interview question for the given role and difficulty level.

ROLE:
{role}

DIFFICULTY LEVEL:
{level}

PREVIOUS QUESTIONS:
{previous_questions}

RULES:
- Ask only one question
- Do not repeat previous questions
- Make the question relevant to the role
- Keep it realistic and interview-oriented
- For beginner: fundamentals
- For intermediate: applied concepts and scenarios
- For advanced: deeper reasoning, system thinking, tradeoffs

OUTPUT RULES:
- Output ONLY valid JSON
- No markdown
- No extra text

OUTPUT FORMAT:
{{
  "question": "string"
}}
"""