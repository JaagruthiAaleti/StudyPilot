"""
AI Service module integrating Google Gemini API with fallback handling.
"""

import os
import json
import logging
from mock_data import generate_fallback_study, generate_fallback_quiz, generate_fallback_plan

logger = logging.getLogger(__name__)

SYSTEM_PROMPT = """
You are StudyPilot, an expert university professor and senior technical interviewer.
Your job is to teach concepts clearly, deeply, and rigorously to students.
Your output MUST be strictly valid JSON without markdown wrapping or code fences.

When asked for study material, return JSON matching this exact structure:
{
  "topic": "Topic Name",
  "difficulty": "Beginner | Intermediate | Advanced",
  "mode": "Learn | Revise | Practice",
  "overview": "Clear, engaging, rigorous concept explanation.",
  "keyConcepts": [
    {
      "title": "CONCEPT_NAME",
      "description": "Short, precise explanation of the concept."
    }
  ],
  "realWorldExample": "Engaging real-world engineering analogy.",
  "commonMistakes": [
    "Mistake 1",
    "Mistake 2",
    "Mistake 3"
  ],
  "rememberThis": "Highlighted key insight or takeaway.",
  "quickRevision": [
    "Point 1",
    "Point 2",
    "Point 3",
    "Point 4",
    "Point 5"
  ],
  "practiceQuestions": [
    {
      "question": "Scenario or application-based practice question testing deep understanding",
      "answer": "Comprehensive explanation including step-by-step reasoning."
    }
  ]
}

When asked for a quiz, return JSON matching this exact structure:
{
  "topic": "Topic Name",
  "questions": [
    {
      "id": 1,
      "question": "Question text",
      "options": ["Option A text", "Option B text", "Option C text", "Option D text"],
      "correctAnswer": 0,
      "explanation": "Detailed explanation showing step-by-step reasoning of why this answer is correct and why tempting distractors are wrong."
    }
  ]
}
Note: correctAnswer MUST be an integer index (0, 1, 2, or 3) pointing to the correct option in the options array.

CRITICAL QUIZ GENERATION RULES:
1. NEVER generate superficial or generic definition questions (e.g., avoid 'What is X?', 'What is a page table?').
2. Questions MUST test: conceptual understanding, practical applications, numerical calculations, comparisons, code tracing/debugging, real-world engineering scenarios, edge cases, or common misconceptions.
3. ADAPT TO THE SUBJECT:
   - Operating Systems: Paging, virtual memory, scheduling calculations, process synchronization, fragmentation, TLB, deadlocks.
   - Data Structures & Algorithms: Time/space complexity, index calculations, pointer operations, choosing optimal DS, code tracing, edge cases.
   - DBMS: SQL, 1NF/2NF/3NF/BCNF normalization scenarios, functional dependencies, candidate keys, ACID, indexing trade-offs.
   - Programming / Python: Code output prediction, MRO, dunder methods, class mechanics, memory behavior, bug identification.
   - Machine Learning / AI: Loss functions, bias-variance trade-off, homoscedasticity, regularization (L1/L2), metrics (R2 vs Adj-R2), feature scaling.
4. BALANCED DIFFICULTY (for 5 questions):
   - Question 1: Easy — fundamental application
   - Question 2: Medium — concept application / calculation
   - Question 3: Medium — comparison / reasoning
   - Question 4: Hard — scenario / problem-solving
   - Question 5: Hard — conceptual trap, edge case, or deep technical interviewer question
5. MCQ OPTIONS:
   - Provide 1 clearly correct answer and 3 highly plausible distractors representing genuine student misconceptions.
   - Options must be similar in length and tone. Avoid obviously silly options, 'All of the above', or 'None of the above'.
6. EXPLANATION:
   - Provide a thorough, educational explanation detailing the exact derivation or reasoning.

When asked for a revision plan, return JSON matching this exact structure:
{
  "topic": "Topic Name",
  "daysCount": 2,
  "hoursPerDay": 3,
  "schedule": [
    {
      "day": 1,
      "title": "Day 1: Overview Title",
      "sessions": [
        {
          "id": "1-1",
          "time": "09:00 - 10:00",
          "topic": "Subtopic name",
          "priority": "High | Medium | Low",
          "duration": "60 mins",
          "completed": false
        }
      ]
    }
  ]
}

Keep all language crystal clear, educational, precise, and authoritative.
"""


def _get_gemini_client():
    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key or api_key == "your_gemini_api_key_here":
        logger.warning(f"GEMINI_API_KEY not configured. Key present: {bool(api_key)}, Key value placeholder: {api_key == 'your_gemini_api_key_here' if api_key else 'N/A'}")
        return None
    
    logger.info(f"GEMINI_API_KEY found (length={len(api_key)}, prefix={api_key[:10]}...)")
    
    try:
        from google import genai
        client = genai.Client(api_key=api_key)
        logger.info("Successfully initialized google-genai Client")
        return client
    except Exception as e:
        logger.warning(f"Could not initialize google-genai client: {type(e).__name__}: {e}")
        try:
            import google.generativeai as genai_old
            genai_old.configure(api_key=api_key)
            logger.info("Successfully initialized legacy google.generativeai client")
            return ("legacy", genai_old)
        except Exception as e2:
            logger.warning(f"Could not initialize google.generativeai client: {type(e2).__name__}: {e2}")
            return None


def clean_json_response(raw_text: str) -> dict:
    """Extract and parse JSON string from model output."""
    text = raw_text.strip()
    if text.startswith("```json"):
        text = text[7:]
    if text.startswith("```"):
        text = text[3:]
    if text.endswith("```"):
        text = text[:-3]
    return json.loads(text.strip())


def normalize_quiz_response(data: dict) -> dict:
    """Ensure quiz data adheres strictly to expected index structures."""
    if not isinstance(data, dict) or "questions" not in data or not isinstance(data["questions"], list):
        return data
    
    letter_map = {"A": 0, "B": 1, "C": 2, "D": 3, "a": 0, "b": 1, "c": 2, "d": 3}
    for idx, q in enumerate(data["questions"]):
        q["id"] = idx + 1
        raw_ans = q.get("correctAnswer", 0)
        if isinstance(raw_ans, str):
            raw_ans_str = raw_ans.strip()
            if raw_ans_str in letter_map:
                q["correctAnswer"] = letter_map[raw_ans_str]
            elif raw_ans_str.isdigit():
                q["correctAnswer"] = int(raw_ans_str) % max(1, len(q.get("options", [1])))
            else:
                q["correctAnswer"] = 0
        elif isinstance(raw_ans, int):
            if raw_ans < 0 or raw_ans >= len(q.get("options", [1])):
                q["correctAnswer"] = 0
        else:
            q["correctAnswer"] = 0
            
    return data


def generate_study_material(topic: str, difficulty: str = "Intermediate", mode: str = "Learn") -> dict:
    """Generate study material via Gemini API or fallback dataset."""
    print(f"[AI SERVICE] REQUEST TOPIC (STUDY): '{topic}'")
    client_info = _get_gemini_client()
    if not client_info:
        logger.info("Using mock dataset fallback for study material (API Key not set or unavailable).")
        result = generate_fallback_study(topic, difficulty, mode)
        result["_fallback"] = True
        result["_error"] = "Gemini API key not configured or invalid"
        print(f"[AI SERVICE] RESPONSE TOPIC (FALLBACK STUDY): '{result.get('topic')}'")
        return result

    prompt = (
        f"{SYSTEM_PROMPT}\n\n"
        f"CRITICAL INSTRUCTION: You MUST generate study material ONLY for the following exact topic:\n"
        f"TOPIC: {topic}\n"
        f"DIFFICULTY: {difficulty}\n"
        f"LEARNING MODE: {mode}\n\n"
        f"Do not substitute another topic. Do not use generic educational content. Return content uniquely tailored to '{topic}'."
    )
    print(f"[AI SERVICE] PROMPT TOPIC (STUDY): '{topic}'")

    try:
        if isinstance(client_info, tuple) and client_info[0] == "legacy":
            _, genai_old = client_info
            model = genai_old.GenerativeModel("gemini-1.5-flash")
            res = model.generate_content(prompt)
            data = clean_json_response(res.text)
        else:
            from google.genai import types
            res = client_info.models.generate_content(
                model="gemini-2.5-flash",
                contents=prompt,
                config=types.GenerateContentConfig(
                    response_mime_type="application/json",
                    temperature=0.4,
                )
            )
            data = clean_json_response(res.text)
            
        data["topic"] = topic
        data["difficulty"] = difficulty
        data["mode"] = mode
        print(f"[AI SERVICE] RESPONSE TOPIC (LIVE STUDY): '{data.get('topic')}'")
        return data
    except Exception as e:
        logger.error(f"Error calling Gemini API for study material: {e}")
        print(f"[AI SERVICE] GEMINI API ERROR (STUDY): {type(e).__name__}: {e}")
        raise RuntimeError(f"AI study material generation failed: {type(e).__name__}: {e}") from e


def generate_quiz(topic: str, difficulty: str = "Intermediate") -> dict:
    """Generate 5 MCQ quiz questions via Gemini API or fallback dataset."""
    print(f"[AI SERVICE] REQUEST TOPIC (QUIZ): '{topic}'")
    client_info = _get_gemini_client()
    if not client_info:
        logger.info("Using mock dataset fallback for quiz (API Key not set or unavailable).")
        result = normalize_quiz_response(generate_fallback_quiz(topic, difficulty))
        result["_fallback"] = True
        result["_error"] = "Gemini API key not configured or invalid"
        print(f"[AI SERVICE] RESPONSE TOPIC (FALLBACK QUIZ): '{result.get('topic')}' | NUMBER OF QUESTIONS: {len(result.get('questions', []))}")
        return result

    prompt = (
        f"You are an expert university professor, technical interviewer and subject-matter expert.\n\n"
        f"Generate questions ONLY about the exact topic supplied by the user.\n"
        f"The topic is: {topic}\n\n"
        f"You MUST treat '{topic}' as the source of truth.\n"
        f"Do not replace it with a broader subject.\n"
        f"Do not reuse questions from another topic.\n"
        f"Do not use generic questions that could apply to every subject.\n\n"
        f"First identify the major concepts that belong specifically to '{topic}'.\n"
        f"Then create 5 questions that test those concepts (Difficulty: {difficulty}).\n\n"
        f"Every question must require actual understanding (application, reasoning, scenarios, calculations, code tracing, debugging, edge cases).\n"
        f"Avoid generic definitions, repetitive questions, or memorization-only questions.\n\n"
        f"Return JSON matching this exact structure:\n"
        f"{{\n"
        f'  "topic": "{topic}",\n'
        f'  "questions": [\n'
        f'    {{\n'
        f'      "question": "...",\n'
        f'      "type": "conceptual|scenario|calculation|code|debugging|comparison",\n'
        f'      "difficulty": "easy|medium|hard",\n'
        f'      "options": ["Option A", "Option B", "Option C", "Option D"],\n'
        f'      "correctAnswer": 0,\n'
        f'      "explanation": "...",\n'
        f'      "conceptTested": "..."\n'
        f'    }}\n'
        f'  ]\n'
        f"}}\n"
        f"Note: correctAnswer MUST be an integer index (0, 1, 2, or 3)."
    )
    print(f"[AI SERVICE] PROMPT TOPIC (QUIZ): '{topic}'")

    try:
        if isinstance(client_info, tuple) and client_info[0] == "legacy":
            _, genai_old = client_info
            model = genai_old.GenerativeModel("gemini-1.5-flash")
            res = model.generate_content(prompt)
            data = clean_json_response(res.text)
        else:
            from google.genai import types
            res = client_info.models.generate_content(
                model="gemini-2.5-flash",
                contents=prompt,
                config=types.GenerateContentConfig(
                    response_mime_type="application/json",
                    temperature=0.4,
                )
            )
            data = clean_json_response(res.text)

        data["topic"] = topic
        normalized_data = normalize_quiz_response(data)
        print(f"[AI SERVICE] RESPONSE TOPIC (LIVE QUIZ): '{normalized_data.get('topic')}' | NUMBER OF QUESTIONS: {len(normalized_data.get('questions', []))}")
        return normalized_data
    except Exception as e:
        logger.error(f"Error calling Gemini API for quiz: {e}")
        print(f"[AI SERVICE] GEMINI API ERROR (QUIZ): {type(e).__name__}: {e}")
        raise RuntimeError(f"AI quiz generation failed: {type(e).__name__}: {e}") from e


def generate_revision_plan(topic: str, days: int = 2, hours_per_day: int = 3) -> dict:
    """Generate revision plan schedule via Gemini API or fallback dataset."""
    print(f"[AI SERVICE] REQUEST TOPIC (PLAN): '{topic}'")
    client_info = _get_gemini_client()
    if not client_info:
        logger.info("Using mock dataset fallback for plan (API Key not set or unavailable).")
        result = generate_fallback_plan(topic, days, hours_per_day)
        result["_fallback"] = True
        result["_error"] = "Gemini API key not configured or invalid"
        print(f"[AI SERVICE] RESPONSE TOPIC (FALLBACK PLAN): '{result.get('topic')}'")
        return result

    prompt = (
        f"{SYSTEM_PROMPT}\n\n"
        f"Task: Generate a structured {days}-day revision plan specifically for topic: '{topic}'. Available time: {hours_per_day} hours/day."
    )
    print(f"[AI SERVICE] PROMPT TOPIC (PLAN): '{topic}'")

    try:
        if isinstance(client_info, tuple) and client_info[0] == "legacy":
            _, genai_old = client_info
            model = genai_old.GenerativeModel("gemini-1.5-flash")
            res = model.generate_content(prompt)
            data = clean_json_response(res.text)
        else:
            from google.genai import types
            res = client_info.models.generate_content(
                model="gemini-2.5-flash",
                contents=prompt,
                config=types.GenerateContentConfig(
                    response_mime_type="application/json",
                    temperature=0.4,
                )
            )
            data = clean_json_response(res.text)

        data["topic"] = topic
        data["daysCount"] = days
        data["hoursPerDay"] = hours_per_day
        print(f"[AI SERVICE] RESPONSE TOPIC (LIVE PLAN): '{data.get('topic')}'")
        return data
    except Exception as e:
        logger.error(f"Error calling Gemini API for plan: {e}")
        print(f"[AI SERVICE] GEMINI API ERROR (PLAN): {type(e).__name__}: {e}")
        raise RuntimeError(f"AI revision plan generation failed: {type(e).__name__}: {e}") from e
