
import { useState } from "react";
import "./App.css";
import Mentor from "./Mentor";
import Library from "./Library";
import Dashboard from "./Dashboard";

const API =
  import.meta.env.VITE_API_URL ||
  "http://127.0.0.1:8000";

function App() {
  const [topic, setTopic] = useState("");
  const [papers, setPapers] = useState([]);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");
  const [searched, setSearched] = useState(false);
  const [page, setPage] = useState("search");
  const [selectedPaper, setSelectedPaper] = useState(null);

  async function searchPapers(event) {
    event.preventDefault();

    if (!topic.trim() || loading) return;

    setLoading(true);
    setError("");
    setPapers([]);
    setSearched(false);

    try {
      const response = await fetch(
        `${API}/search?topic=${encodeURIComponent(topic)}`
      );

      if (!response.ok) {
        throw new Error("Search failed");
      }

      const data = await response.json();

      setPapers(data.papers || []);
      setSearched(true);

    } catch {
      setError(
        "Unable to search. Please check your Python backend."
      );
    } finally {
      setLoading(false);
    }
  }

  function openPaper(paper) {
    setSelectedPaper(paper);
    setPage("mentor");
  }

  function uploadPaper() {
    setSelectedPaper(null);
    setPage("mentor");
  }

  return (
    <div className="app">

      <header className="sf-navbar">

        <div
          className="sf-brand"
          onClick={() => setPage("search")}
        >
          <div className="sf-logo">S</div>

          <div>
            <h2>ScholarFlow<span> AI</span></h2>
            <small>Research Intelligence</small>
          </div>
        </div>

        <nav className="sf-navigation">

          <button
            className={page === "search" ? "active" : ""}
            onClick={() => setPage("search")}
          >
            Discover
          </button>

          <button
            className={page === "library" ? "active" : ""}
            onClick={() => setPage("library")}
          >
            My Library
          </button>

          <button
            className={page === "dashboard" ? "active" : ""}
            onClick={() => setPage("dashboard")}
          >
            Dashboard
          </button>

        </nav>

      </header>

      <main>

        {page === "dashboard" && (
          <Dashboard
            onBack={() => setPage("search")}
          />
        )}

        {page === "library" && (
          <Library
            onBack={() => setPage("search")}
            onResume={(paper) => {
              setSelectedPaper({
                ...paper,
                resume: true
              });

              setPage("mentor");
            }}
          />
        )}

        {page === "mentor" && (
          <Mentor
            paper={selectedPaper}
            onBack={() => setPage("search")}
          />
        )}

        {page === "search" && (
          <div className="sf-discovery">

            <section className="sf-hero">

              <div className="sf-eyebrow">
                ✦ AI-POWERED RESEARCH INTELLIGENCE
              </div>

              <h1>
                Discover knowledge.
                <br />
                <span>Understand research.</span>
              </h1>

              <p>
                Explore academic literature, master complex
                concepts, and learn with your personal
                AI research mentor.
              </p>

              <form
                className="sf-search"
                onSubmit={searchPapers}
              >
                <span className="sf-search-icon">⌕</span>

                <input
                  type="text"
                  placeholder="Search a research topic..."
                  value={topic}
                  onChange={(e) => setTopic(e.target.value)}
                />

                <button disabled={loading}>
                  {loading ? "Searching..." : "Search →"}
                </button>
              </form>

              <div className="sf-suggestions">

                <span>Explore:</span>

                {[
                  "Large Language Models",
                  "Retrieval Augmented Generation",
                  "Computer Vision",
                  "Distributed Systems"
                ].map(item => (
                  <button
                    key={item}
                    onClick={() => setTopic(item)}
                  >
                    {item}
                  </button>
                ))}

              </div>

            </section>

            <section className="sf-upload">

              <div className="sf-upload-icon">
                ↥
              </div>

              <div className="sf-upload-content">

                <h2>Already have a research paper?</h2>

                <p>
                  Upload a PDF and turn it into an
                  interactive learning experience.
                </p>

              </div>

              <button onClick={uploadPaper}>
                Upload PDF →
              </button>

            </section>

            {error && (
              <div className="sf-error">
                {error}
              </div>
            )}

            {loading && (
              <section className="sf-loading">

                <div className="sf-spinner" />

                <h3>Discovering research papers</h3>

                <p>
                  Searching academic literature for
                  your topic...
                </p>

              </section>
            )}

            {searched && (
              <div className="sf-results-heading">

                <div>
                  <h2>Research Results</h2>
                  <p>
                    Explore papers related to your search.
                  </p>
                </div>

                <span>
                  {papers.length} papers found
                </span>

              </div>
            )}

            {searched && papers.length === 0 && (
              <div className="sf-empty">
                <h3>No research papers found</h3>
                <p>Try a different research topic.</p>
              </div>
            )}

            <section className="sf-results">

              {papers.map((paper, index) => (

                <article
                  className="sf-paper"
                  key={`${paper.doi || paper.title}-${index}`}
                >

                  <div className="sf-paper-meta">

                    <span className="sf-source">
                      {paper.source || "Research Paper"}
                    </span>

                    {paper.year && (
                      <span className="sf-year">
                        {paper.year}
                      </span>
                    )}

                    <span className="sf-paper-number">
                      {String(index + 1).padStart(2, "0")}
                    </span>

                  </div>

                  <h3>{paper.title}</h3>

                  {paper.doi && (
                    <p className="sf-doi">
                      DOI: {paper.doi}
                    </p>
                  )}

                  {paper.abstract && (
                    <p className="sf-abstract">
                      {paper.abstract}
                    </p>
                  )}

                  <div className="sf-paper-footer">

                    <div className="sf-paper-links">

                      {paper.url && (
                        <a
                          href={paper.url}
                          target="_blank"
                          rel="noreferrer"
                        >
                          ↗ View Paper
                        </a>
                      )}

                      {paper.pdf_url && (
                        <a
                          href={paper.pdf_url}
                          target="_blank"
                          rel="noreferrer"
                        >
                          ▤ Open PDF
                        </a>
                      )}

                    </div>

                    <button
                      className="sf-teach-button"
                      onClick={() => openPaper(paper)}
                    >
                      <span>✦</span>

                      Teach Me This Paper

                      <span>→</span>
                    </button>

                    <div className="sf-paper-caption">
                      AI Mentor · Citations · Interactive Quizzes
                    </div>

                  </div>

                </article>

              ))}

            </section>

            <footer className="sf-footer">

              <strong>ScholarFlow AI</strong>

              <p>
                Built for curious minds and
                research-driven learning.
              </p>

              <span>
                Hybrid RAG · Semantic Search · Generative AI
              </span>

            </footer>

          </div>
        )}

      </main>

    </div>
  );
}

export default App;
