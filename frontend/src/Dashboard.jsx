
import { useState, useEffect } from "react";

const API = "http://127.0.0.1:8000";

function Dashboard({ onBack }) {
  const [data, setData] = useState(null);
  const [error, setError] = useState("");

  useEffect(() => {
    async function loadDashboard() {
      try {
        const response = await fetch(`${API}/dashboard`);

        if (!response.ok) {
          throw new Error("Unable to load dashboard.");
        }

        setData(await response.json());
      } catch (err) {
        setError(err.message);
      }
    }

    loadDashboard();
  }, []);

  return (
    <section className="dashboard">

      <button onClick={onBack}>
        Back to Search
      </button>

      <h1>Learning Dashboard</h1>

      <p>Track your research and learning performance.</p>

      {error && <p className="error">{error}</p>}

      {!data && !error && <p>Loading dashboard...</p>}

      {data && (
        <>
          <div className="dashboard-grid">

            {[
              ["Papers Studied", data.papers],
              ["Learning Sessions", data.sessions],
              ["Quizzes Completed", data.quizzes],
              ["Overall Accuracy", `${data.accuracy}%`],
              ["Questions Answered", data.questions],
              ["Correct Answers", data.correct]
            ].map(([label, value]) => (
              <div className="dashboard-stat" key={label}>
                <p>{label}</p>
                <h2>{value}</h2>
              </div>
            ))}

          </div>

          <div className="dashboard-panel">

            <h2>Quiz Performance</h2>

            {data.history.length === 0 && (
              <p>No saved quiz results yet.</p>
            )}

            <div className="performance-chart">

              {[...data.history].reverse().map((quiz, i) => {
                const percentage = quiz.total
                  ? Math.round(quiz.score / quiz.total * 100)
                  : 0;

                return (
                  <div className="performance-item" key={i}>

                    <span>{percentage}%</span>

                    <div className="performance-track">
                      <div
                        className="performance-bar"
                        style={{ height: `${percentage}%` }}
                      />
                    </div>

                    <span>Quiz {i + 1}</span>

                  </div>
                );
              })}

            </div>

          </div>

          <div className="dashboard-panel">

            <h2>Quiz History</h2>

            {data.history.map((quiz, i) => (
              <div className="history-row" key={i}>

                <div>
                  <h3>{quiz.title}</h3>
                  <p>{quiz.created_at}</p>
                </div>

                <div className="history-score">
                  {quiz.score}/{quiz.total}
                </div>

              </div>
            ))}

          </div>
        </>
      )}

    </section>
  );
}

export default Dashboard;
