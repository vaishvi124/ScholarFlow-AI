
import { useState, useEffect, useRef } from "react";
import ReactMarkdown from "react-markdown";
import remarkGfm from "remark-gfm";
import remarkMath from "remark-math";
import rehypeKatex from "rehype-katex";
import "katex/dist/katex.min.css";
import Quiz from "./Quiz";

const API = "http://127.0.0.1:8000";

function Mentor({ onBack, paper }) {
  const [file, setFile] = useState(null);
  const [sessionId, setSessionId] = useState("");
  const [messages, setMessages] = useState([]);
  const [question, setQuestion] = useState("");
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");
  const [showUpload, setShowUpload] = useState(!paper);
  const [pdfUrl, setPdfUrl] = useState("");
  const [showPdf, setShowPdf] = useState(true);
  const [pdfPage, setPdfPage] = useState(1);

  const started = useRef(false);
  const busy = useRef(false);

  // Create PDF preview
  useEffect(() => {
    if (file) {
      const url = URL.createObjectURL(file);

      setPdfUrl(url);

      return () => URL.revokeObjectURL(url);
    }

    setPdfUrl(paper?.pdf_url || "");
  }, [file, paper]);

  // Start learning
  async function startLearning(selectedFile = null) {
    if ((!selectedFile && !paper) || busy.current) return;

    busy.current = true;
    setLoading(true);
    setError("");

    try {
      let response;

      if (selectedFile) {
        const formData = new FormData();
        formData.append("file", selectedFile);

        response = await fetch(`${API}/mentor/upload`, {
          method: "POST",
          body: formData
        });
      } else {
        response = await fetch(`${API}/mentor/paper`, {
          method: "POST",
          headers: {
            "Content-Type": "application/json"
          },
          body: JSON.stringify(paper)
        });
      }

      const data = await response.json();

      if (!response.ok) {
        throw new Error(
          typeof data.detail === "string"
            ? data.detail
            : "Unable to read paper."
        );
      }

      setSessionId(data.session_id);

      setMessages([
        {
          role: "Mentor",
          text: data.reply
        }
      ]);

      setShowUpload(false);

    } catch (err) {
      setError(err.message);
      setShowUpload(true);

    } finally {
      setLoading(false);
      busy.current = false;
    }
  }

 async function resumeLearning() {
  busy.current = true;
  setLoading(true);
  setError("");

  try {
    const response = await fetch(
      `${API}/library/resume/${paper.session_id}`
    );

    if (!response.ok) {
      throw new Error("Unable to restore session.");
    }

    const data = await response.json();

    setSessionId(data.session_id);

    setPdfUrl(`${API}${data.pdf_url}`);

    setMessages(
      data.messages
        .filter((m, index) => !(
          index === 0 && m.role === "user"
        ))
        .map(m => ({
          role: m.role === "user" ? "You" : "Mentor",
          text: m.content
        }))
    );

    setShowUpload(false);

  } catch (err) {
    setError(err.message);

  } finally {
    setLoading(false);
    busy.current = false;
  }
}


useEffect(() => {
  if (paper && !started.current) {
    started.current = true;

    if (paper.resume) {
      resumeLearning();
    } else {
      startLearning();
    }
  }
}, [paper]);

  // Send follow-up questions
  
async function sendMessage(text) {
  if (!text.trim() || busy.current || !sessionId) return;

  busy.current = true;
  setLoading(true);
  setError("");
  setQuestion("");

  const normalized = text.toLowerCase().trim();

  const isQuiz = [
    "quiz me",
    "generate a quiz",
    "give me a quiz",
    "give me mcqs",
    "test my understanding",
    "10 mcqs",
    "10 questions"
  ].some(phrase => normalized.includes(phrase));

  setMessages(prev => [
    ...prev,
    { role: "You", text },
    { role: "Mentor", text: "" }
  ]);

  let receivedText = "";

  function updateAnswer(answer) {
    setMessages(prev => [
      ...prev.slice(0, -1),
      { role: "Mentor", text: answer }
    ]);
  }

  try {
    const endpoint = isQuiz
      ? "/mentor/chat"
      : "/mentor/stream";

    const response = await fetch(`${API}${endpoint}`, {
      method: "POST",
      headers: {
        "Content-Type": "application/json"
      },
      body: JSON.stringify({
        session_id: sessionId,
        message: text
      })
    });

    if (!response.ok) {
      throw new Error("Unable to generate response.");
    }

    // Quizzes require complete validated JSON
    if (isQuiz) {
      const data = await response.json();

      receivedText = data.reply;
      updateAnswer(receivedText);

    } else {
      // Stream normal explanations
      if (!response.body) {
        throw new Error("Streaming is unavailable.");
      }

      const reader = response.body.getReader();
      const decoder = new TextDecoder();

      try {
        while (true) {
          const { done, value } = await reader.read();

          if (done) break;

          receivedText += decoder.decode(value, {
            stream: true
          });

          updateAnswer(receivedText);
        }

        receivedText += decoder.decode();
        updateAnswer(receivedText);

      } finally {
        reader.releaseLock();
      }
    }

  } catch (err) {
    setError(err.message);
    setQuestion(text);

    if (!receivedText) {
      setMessages(prev => prev.slice(0, -2));
    } else {
      updateAnswer(
        receivedText + "\n\n[Response interrupted.]"
      );
    }

  } finally {
    setLoading(false);
    busy.current = false;
  }
}


  return (
    <section className="mentor">

      <button onClick={onBack}>
        Back to Search
      </button>

      <h1>Personal Research Mentor</h1>

      <p>
        Understand your paper, one concept at a time.
      </p>

      {(paper || file) && (
        <div className="paper">

          <span className="source">
            Currently studying
          </span>

          <h3>
            {file?.name || paper?.title}
          </h3>

        </div>
      )}

      {error && (
        <p className="error">{error}</p>
      )}

      {!sessionId && showUpload && !loading && (
        <div className="upload-box">

          <h2>
            {paper
              ? "Upload an accessible copy of the paper"
              : "Upload your research paper"}
          </h2>

          <input
            type="file"
            accept=".pdf,application/pdf"
            disabled={loading}
            onChange={e =>
              setFile(e.target.files[0] || null)
            }
          />

          <button
            onClick={() => startLearning(file)}
            disabled={!file || loading}
          >
            Start Learning
          </button>

        </div>
      )}

      {loading && !sessionId && (
        <div className="upload-box">

          <h2>Preparing your lesson...</h2>

          <p>
            {paper && !file
              ? "Retrieving and processing the open-access PDF."
              : "Reading and indexing your uploaded research paper."}
          </p>

          <p>
            Your research mentor will begin shortly.
          </p>

        </div>
      )}

      {sessionId && pdfUrl && (
        <button
          onClick={() => setShowPdf(prev => !prev)}
        >
          {showPdf ? "Hide PDF" : "Show PDF"}
        </button>
      )}

      <div
        className={
          sessionId && pdfUrl && showPdf
            ? "learning-layout split-view"
            : "learning-layout"
        }
      >

        {/* Left side: PDF viewer */}

        {sessionId && pdfUrl && showPdf && (
          <div className="pdf-panel">

            <h3>Original Research Paper</h3>

           <iframe
  key={`${pdfUrl}-${pdfPage}`}
  src={`${pdfUrl.split("#")[0]}#page=${pdfPage}`}
  title="Research Paper PDF"
  width="100%"
  height="750"
/>

            <a
              href={pdfUrl}
              target="_blank"
              rel="noreferrer"
            >
              Open PDF in new tab
            </a>

          </div>
        )}

        {/* Right side: AI Research Mentor */}

        <div className="chat-panel">

          <div className="conversation">

            {messages.map((message, index) => (
              <div
                key={index}
                className={
                  message.role === "You"
                    ? "user-message"
                    : "mentor-message"
                }
              >

                <strong>{message.role}</strong>

                
<ReactMarkdown
  remarkPlugins={[remarkGfm, remarkMath]}
  rehypePlugins={[rehypeKatex]}
  components={{
    pre: ({ children }) => {
      if (children?.props?.className === "language-quiz") {
        try {
          const quiz = JSON.parse(
            String(children.props.children)
          );

          const valid =
            Array.isArray(quiz.questions) &&
            quiz.questions.length > 0 &&
            quiz.questions.every(q =>
              typeof q.question === "string" &&
              Array.isArray(q.options) &&
              q.options.length === 4 &&
              q.options.every(o => typeof o === "string") &&
              Number.isInteger(q.correct) &&
              q.correct >= 0 &&
              q.correct < 4 &&
              typeof q.explanation === "string"
            );

          if (!valid) {
            throw new Error("Invalid quiz format");
          }

          return (
            <Quiz
  questions={quiz.questions}
  sessionId={sessionId}
  onComplete={sendMessage}
/>
          );

        } catch {
          return (
            <p>
              Unable to display quiz.
              Please ask the mentor to regenerate it.
            </p>
          );
        }
      }

      return <pre>{children}</pre>;
    },

    a: ({ href, children }) => {
      const match = href?.match(/^#page=(\d+)$/);

      if (match) {
        return (
          <button
            type="button"
            className="citation-link"
            onClick={() => {
              setPdfPage(Number(match[1]));
              setShowPdf(true);
            }}
            disabled={!pdfUrl}
          >
            {children}
          </button>
        );
      }

      return (
        <a
          href={href}
          target="_blank"
          rel="noreferrer"
        >
          {children}
        </a>
      );
    }
  }}
>
  {message.text}
</ReactMarkdown>


              </div>
            ))}

          </div>

          {loading && sessionId && (
             <div className="thinking-indicator">
              <span className="thinking-dot"></span>
              <span className="thinking-dot"></span>
              <span className="thinking-dot"></span>
              <span>Mentor is working...</span>
          </div>
)}

          {sessionId && (
            <>

              <div className="mentor-actions">

                {[
                  "Continue",
                  "Explain differently",
                  "Go deeper",
                  "Give me an example",
                  "Explain the equations",
                  "Quiz me"
                ].map(text => (
                  <button
                    key={text}
                    disabled={loading}
                    onClick={() => sendMessage(text)}
                  >
                    {text}
                  </button>
                ))}

              </div>

              <form
                onSubmit={e => {
                  e.preventDefault();
                  sendMessage(question);
                }}
              >

                <input
                  value={question}
                  onChange={e =>
                    setQuestion(e.target.value)
                  }
                  placeholder="Ask anything about this paper..."
                  disabled={loading}
                />

                <button
                  disabled={loading || !question.trim()}
                >
                  Send
                </button>

              </form>

            </>
          )}

        </div>

      </div>

    </section>
  );
}

export default Mentor;
