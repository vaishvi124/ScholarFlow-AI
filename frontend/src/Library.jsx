import { useState, useEffect } from "react";

const API = "http://127.0.0.1:8000";

function Library({ onBack, onResume }) {
  const [papers, setPapers] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");

  useEffect(() => {
    async function loadLibrary() {
      try {
        const response = await fetch(`${API}/library`);

        if (!response.ok) {
          throw new Error("Unable to load library.");
        }

        const data = await response.json();
        setPapers(data.papers);
      } catch (err) {
        setError(err.message);
      } finally {
        setLoading(false);
      }
    }

    loadLibrary();
  }, []);

  return (
    <section className="library">

      <button onClick={onBack}>
        Back to Search
      </button>

      <h1>My Research Library</h1>

      <p>Continue learning where you left off.</p>

      {loading && <p>Loading your library...</p>}

      {error && <p className="error">{error}</p>}

      {!loading && !error && papers.length === 0 && (
        <div className="upload-box">
          <h2>No saved papers yet</h2>
          <p>Start learning a paper to build your library.</p>
        </div>
      )}

      <div className="library-grid">

        {papers.map(paper => (
          <article
            className="library-card"
            key={paper.session_id}
          >

            <span className="source">
              Saved Paper
            </span>

            <h3>{paper.title}</h3>

            {paper.doi && <p>DOI: {paper.doi}</p>}

            <p>
              Last studied: {paper.updated_at}
            </p>

            <button onClick={() => onResume(paper)}>
              Resume Learning
            </button>

          </article>
        ))}

      </div>

    </section>
  );
}

export default Library;