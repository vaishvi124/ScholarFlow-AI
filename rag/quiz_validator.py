import json
import re


def validate_quiz(answer, allowed_pages):

    blocks = re.findall(
        r"```(?:json|quiz)\s*(.*?)```",
        answer,
        re.DOTALL | re.IGNORECASE
    )

    if len(blocks) != 1:
        return False, "Expected exactly one quiz JSON block."

    try:
        quiz = json.loads(blocks[0])
    except json.JSONDecodeError:
        return False, "Invalid JSON."

    if not isinstance(quiz, dict):
        return False, "Quiz must be a JSON object."

    questions = quiz.get("questions")

    if not isinstance(questions, list):
        return False, "Missing questions array."

    if len(questions) != 10:
        return False, "Quiz must contain exactly 10 questions."

    seen = set()

    for i, q in enumerate(questions):

        if not isinstance(q, dict):
            return False, f"Invalid question {i + 1}."

        question = q.get("question", "")
        options = q.get("options")
        correct = q.get("correct")
        explanation = q.get("explanation", "")
        page = q.get("page")

        if not isinstance(question, str) or not question.strip():
            return False, "Invalid question text."

        normalized = " ".join(question.lower().split())

        if normalized in seen:
            return False, "Duplicate question detected."

        seen.add(normalized)

        if not isinstance(options, list) or len(options) != 4:
            return False, "Each question needs four options."

        if not all(
            isinstance(o, str) and o.strip()
            for o in options
        ):
            return False, "Invalid option."

        if len({o.strip().lower() for o in options}) != 4:
            return False, "Duplicate options."

        if type(correct) is not int or not 0 <= correct <= 3:
            return False, "Invalid correct answer index."

        if not isinstance(explanation, str) or not explanation.strip():
            return False, "Missing explanation."

        if type(page) is not int or page not in allowed_pages:
            return False, "Invalid PDF page citation."

    return True, ""