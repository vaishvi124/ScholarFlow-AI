
import { useState } from "react";
import "./App.css";
import Mentor from "./Mentor";
import Library from "./Library";
import Dashboard from "./Dashboard";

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

    if (!topic.trim()) return;

    setLoading(true);
    setError("");
    setPapers([]);
    setSearched(false);

    try {
      const response = await fetch(
        `http://127.0.0.1:8000/search?topic=${encodeURIComponent(topic)}`
      );

      if (!response.ok) {
        throw new Error("Search failed");
      }

      const data = await response.json();

      setPapers(data.papers);
      setSearched(true);
    } catch {
      setError("Unable to search. Check your Python backend.");
    } finally {
      setLoading(false);
    }
  }
  if (page === "dashboard") {
  return (
    <div className="app">
      <header>
        <h2>ScholarFlow AI</h2>

        <button onClick={() => setPage("library")}>
          My Library
        </button>
      </header>

      <main>
        <Dashboard
          onBack={() => setPage("search")}
        />
      </main>
    </div>
  );
}
    if (page === "library") {
    return (
      <div className="app">
        <header>
          <h2>ScholarFlow AI</h2>
          <button onClick={() => setPage("library")}>
  My Library
</button>
        </header>

        <main>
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
        </main>
      </div>
    );
  }
  if (page === "mentor") {
    return (
      <div className="app">
        <header>
          <h2>ScholarFlow AI</h2>
          <button onClick={() => setPage("library")}>
  My Library
</button>
        </header>
  
        <main>
        <Mentor
  paper={selectedPaper}
  onBack={() => setPage("search")}
/>
        </main>
      </div>
    );
  }

  return (
    <div className="app">
     <header>
  <h2>ScholarFlow AI</h2>

  <button onClick={() => setPage("library")}>
    My Library
  </button>

  <button onClick={() => setPage("dashboard")}>
    Dashboard
  </button>

  <span>Your Personal Research Assistant</span>
</header>

      <main>
        <section className="hero">
          <h1>Discover. Understand. Research.</h1>

          <p>
            Find academic papers and explore research
            with your personal AI mentor.
          </p>

          <form onSubmit={searchPapers}>
            <input
              type="text"
              placeholder="Enter a research topic..."
              value={topic}
              onChange={(e) => setTopic(e.target.value)}
            />

            <button disabled={loading}>
              {loading ? "Searching..." : "Search"}
            </button>
          </form>
        </section>
        <div className="upload-box">
        <h2>Already have a research paper?</h2>

  <p>
    Upload your PDF and learn with your
    personal AI research mentor.
  </p>

  <button onClick={() => {
  setSelectedPaper(null);
  setPage("mentor");
}}>
  Upload PDF & Start Learning
</button>
</div>

        {error && <p className="error">{error}</p>}

        {searched && (
          <h3>{papers.length} research papers found</h3>
        )}

        <section className="results">
          {papers.map((paper, index) => (
            <article className="paper" key={index}>
              <span className="source">{paper.source}</span>

              <h3>{paper.title}</h3>

              {paper.doi && (
                <p>DOI: {paper.doi}</p>
              )}

              <div className="links">
                {paper.url && (
                  <a href={paper.url}
                     target="_blank"
                     rel="noreferrer">
                    View Paper
                  </a>
                )}

                {paper.pdf_url && (
                  <a href={paper.pdf_url}
                     target="_blank"
                     rel="noreferrer">
                    Open PDF
                  </a>
                )}
              </div>
              <button
  className="learn-button"
  onClick={() => {
    setSelectedPaper(paper);
    setPage("mentor");
  }}
>
  Teach Me This Paper
</button>
            </article>
          ))}
        </section>
      </main>
    </div>
  );
}

export default App;
