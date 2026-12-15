
import { useState } from "react";

function Quiz({ questions, onComplete, sessionId }) {
  const [current, setCurrent] = useState(0);
  const [answers, setAnswers] = useState({});
  const [finished, setFinished] = useState(false);

  const total = questions.length;
  const answeredCount = Object.keys(answers).length;

  const score = questions.filter(
    (q, i) => answers[i] === q.correct
  ).length;

  const percentage = Math.round((score / total) * 100);
  const progress = (answeredCount / total) * 100;

  const q = questions[current];
  const answered = answers[current] !== undefined;
  const [saved, setSaved] = useState(false);
const [saving, setSaving] = useState(false);
const [saveError, setSaveError] = useState("");

  function selectAnswer(index) {
    if (answered) return;

    setAnswers(prev => ({
      ...prev,
      [current]: index
    }));
  }
  async function saveQuizResults() {
  if (saved || saving) return;

  if (!sessionId) {
    setSaveError("Learning session not found.");
    return;
  }

  setSaving(true);
  setSaveError("");

  const results = questions.map((q, i) => ({
    question: q.question,
    options: q.options,
    selected: answers[i],
    correct: q.correct,
    explanation: q.explanation,
    page: q.page ?? null
  }));

  try {
    const response = await fetch(
      "http://127.0.0.1:8000/quiz/save",
      {
        method: "POST",
        headers: {
          "Content-Type": "application/json"
        },
        body: JSON.stringify({
          session_id: sessionId,
          score,
          total,
          results
        })
      }
    );

    if (!response.ok) {
      throw new Error("Unable to save quiz.");
    }

    setSaved(true);

  } catch (err) {
    setSaveError(err.message);
  } finally {
    setSaving(false);
  }
}

  function retryQuiz() {
  setAnswers({});
  setCurrent(0);
  setFinished(false);
  setSaved(false);
  setSaveError("");
}

  function discussResults() {
    const results = questions.map((q, i) => ({
      question: q.question,
      selected: q.options[answers[i]],
      correct: q.options[q.correct],
      isCorrect: answers[i] === q.correct
    }));

    onComplete(
      "Review my quiz results, explain my mistakes, " +
      "and help me improve my understanding: " +
      JSON.stringify(results)
    );
  }

  return (
    <div className="quiz-container">

      <div className="quiz-header">
        <h2>Knowledge Check</h2>
        <span>{answeredCount}/{total} answered</span>
      </div>

      <div className="quiz-progress">
        <div
          className="quiz-progress-fill"
          style={{ width: `${progress}%` }}
        />
      </div>

      {!finished ? (
        <>
          <div className="quiz-meta">
            <span>
              Question {current + 1} of {total}
            </span>

            <span>Score: {score}/{total}</span>
          </div>

          <div className="quiz-question">

            <h3>{q.question}</h3>

            {q.options.map((option, index) => {
              let className = "quiz-option";

              if (answered && index === q.correct) {
                className += " correct-option";
              } else if (
                answered &&
                answers[current] === index
              ) {
                className += " wrong-option";
              }

              return (
                <button
                  type="button"
                  key={index}
                  className={className}
                  disabled={answered}
                  onClick={() => selectAnswer(index)}
                >
                  <span className="option-letter">
                    {String.fromCharCode(65 + index)}
                  </span>

                  <span className="option-text">
                    {option}
                  </span>

                  {answered && index === q.correct && (
                    <span>✓</span>
                  )}

                  {answered &&
                    answers[current] === index &&
                    index !== q.correct && (
                      <span>✕</span>
                    )}
                </button>
              );
            })}

            {answered && (
              <div className="quiz-feedback">

                <strong
                  className={
                    answers[current] === q.correct
                      ? "feedback-correct"
                      : "feedback-wrong"
                  }
                >
                  {answers[current] === q.correct
                    ? "Correct!"
                    : "Incorrect answer"}
                </strong>

                {answers[current] !== q.correct && (
                  <p>
                    Correct answer:{" "}
                    {String.fromCharCode(65 + q.correct)}
                    . {q.options[q.correct]}
                  </p>
                )}

                <p>{q.explanation}</p>

                {q.page && (
                  <p className="quiz-source">
                    Source: PDF Page {q.page}
                  </p>
                )}

              </div>
            )}

          </div>

          <div className="quiz-navigation">

            <button
              type="button"
              disabled={current === 0}
              onClick={() =>
                setCurrent(prev => prev - 1)
              }
            >
              ← Previous
            </button>

            <button
              type="button"
              disabled={
                !answered ||
                (current === total - 1 &&
                  answeredCount !== total)
              }
              onClick={() => {
                if (current === total - 1) {
                  setFinished(true);
                } else {
                  setCurrent(prev => prev + 1);
                }
              }}
            >
              {current === total - 1
                ? "Finish Quiz"
                : "Next Question →"}
            </button>

          </div>
        </>
      ) : (
        <div className="quiz-summary">

          <h2>Quiz Completed!</h2>

          <div className="quiz-final-score">
            {percentage}%
          </div>

          <h3>{score} out of {total} correct</h3>

          <p>
            {percentage >= 80
              ? "Excellent understanding!"
              : percentage >= 60
                ? "Good progress. Review your mistakes."
                : "Keep learning and try again."}
          </p>

          <div className="quiz-statistics">

            <div className="quiz-stat">
              <h3>{score}</h3>
              <p>Correct</p>
            </div>

            <div className="quiz-stat">
              <h3>{total - score}</h3>
              <p>Incorrect</p>
            </div>

          </div>
                <button
  type="button"
  disabled={saved || saving}
  onClick={saveQuizResults}
>
  {saved
    ? "Results Saved"
    : saving
      ? "Saving..."
      : "Save Quiz Results"}
</button>

{saveError && (
  <p className="error">{saveError}</p>
)}
          <button
            type="button"
            onClick={() => {
              setCurrent(0);
              setFinished(false);
            }}
          >
            Review Answers
          </button>

          <button type="button" onClick={retryQuiz}>
            Retry Quiz
          </button>

          <button
            type="button"
            onClick={discussResults}
          >
            Discuss Mistakes with Mentor
          </button>

        </div>
      )}

    </div>
  );
}

export default Quiz;
