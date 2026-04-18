# AI Tutor and Student Support System

## Overview
An AI-powered learning platform that supports both quiz-based learning and interview preparation.

## Features
- Quiz generation by subject, topic, and difficulty level
- AI-based answer evaluation
- Explanations for all answers
- Weakness detection and suggestions
- Interview mode with role-based questions
- Dashboard with subject-wise and role-wise performance
- Supabase database integration

## Tech Stack
- Backend: FastAPI
- Frontend: Streamlit
- AI Model: DeepSeek via OpenRouter
- Database: Supabase

## Run Locally

### Backend
```bash
uvicorn backend.main:app --reload
streamlit run frontend/app.py