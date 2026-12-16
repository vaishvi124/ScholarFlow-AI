
import json
import shutil

from pathlib import Path
from uuid import uuid4

from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse, StreamingResponse
from pydantic import BaseModel

from database.db import init_db
from database.storage import (
    save_paper,
    save_session,
    save_message,
    get_messages,
    get_library,
    get_session,
    save_quiz,
    get_quizzes,
    get_dashboard
)

from tools.pdf_downloader import download_pdf

from agents.researcher import research_agent
from agents.analyzer import analysis_agent
from agents.comparator import comparison_agent

from rag.vector_store import (
    load_or_create_index,
    get_paper_id
)

from rag.conversation import ConversationalRAG


app = FastAPI(title="ScholarFlow AI")

init_db()


app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173"
    ],
    allow_methods=["*"],
    allow_headers=["*"]
)


# Request Models

class Paper(BaseModel):
    title: str
    abstract: str = ""


class ComparisonRequest(BaseModel):
    paper1: Paper
    paper2: Paper


class MentorMessage(BaseModel):
    session_id: str
    message: str


class QuizResult(BaseModel):
    session_id: str
    score: int
    total: int
    results: list[dict]


# Active Mentor Sessions

mentor_sessions = {}


# Home

@app.get("/")
def home():

    return {
        "message": "Welcome to ScholarFlow AI"
    }


# Research Discovery

@app.get("/search")
def search(topic: str):

    papers = research_agent(topic)

    return {
        "topic": topic,
        "total": len(papers),
        "papers": papers
    }


# Paper Analysis

@app.post("/analyze")
def analyze(paper: Paper):

    result = analysis_agent(
        paper.model_dump()
    )

    return {"analysis": result}


# Paper Comparison

@app.post("/compare")
def compare(request: ComparisonRequest):

    result = comparison_agent(
        request.paper1.model_dump(),
        request.paper2.model_dump()
    )

    return {"comparison": result}


# Initialize Research Learning Session

def start_learning(
    file_path,
    title=None,
    doi=None,
    pdf_url=None
):

    file_path = Path(file_path)

    paper_id = get_paper_id(file_path)

    folder = Path("saved_papers").resolve()
    folder.mkdir(exist_ok=True)

    permanent_path = folder / f"{paper_id}.pdf"

    if not permanent_path.exists():

        shutil.copy2(
            file_path,
            permanent_path
        )

    index, chunks = load_or_create_index(
        permanent_path
    )

    mentor = ConversationalRAG(
        chunks,
        index
    )

    session_id = str(uuid4())

    question = (
        "Introduce this paper, explain its motivation "
        "and central contribution in simple words."
    )

    reply = mentor.ask(question)

    save_paper(
        paper_id,
        title or file_path.stem,
        str(permanent_path),
        doi,
        pdf_url
    )

    save_session(
        session_id,
        paper_id
    )

    save_message(
        session_id,
        "user",
        question
    )

    save_message(
        session_id,
        "assistant",
        reply
    )

    mentor_sessions[session_id] = mentor

    return {
        "session_id": session_id,
        "reply": reply
    }


# Manual PDF Upload

@app.post("/mentor/upload")
def upload_paper(file: UploadFile = File(...)):

    content = file.file.read(
        20 * 1024 * 1024 + 1
    )

    if len(content) > 20 * 1024 * 1024:

        raise HTTPException(
            400,
            "PDF is too large."
        )

    if not content.startswith(b"%PDF-"):

        raise HTTPException(
            400,
            "Upload a valid PDF."
        )

    folder = Path("papers")
    folder.mkdir(exist_ok=True)

    file_path = folder / f"{uuid4()}.pdf"

    file_path.write_bytes(content)

    try:

        return start_learning(
            file_path,
            title=Path(
                file.filename or "Research Paper"
            ).stem
        )

    except ValueError as error:

        raise HTTPException(
            400,
            str(error)
        )

    finally:

        file_path.unlink(missing_ok=True)


# Learn a Searched Research Paper

@app.post("/mentor/paper")
def learn_paper(paper: dict):

    if not paper.get("title"):

        raise HTTPException(
            400,
            "Research paper title is required."
        )

    file_path = download_pdf(paper)

    if not file_path:

        raise HTTPException(
            404,
            "Open-access PDF unavailable. "
            "Please upload a copy."
        )

    try:

        return start_learning(
            Path(file_path),
            title=paper.get("title") or "Research Paper",
            doi=paper.get("doi"),
            pdf_url=paper.get("pdf_url")
        )

    except ValueError as error:

        raise HTTPException(
            400,
            str(error)
        )


# Conversational Mentor

@app.post("/mentor/chat")
def mentor_chat(request: MentorMessage):

    mentor = mentor_sessions.get(
        request.session_id
    )

    if mentor is None:

        raise HTTPException(
            404,
            "Session not found."
        )

    reply = mentor.ask(
        request.message
    )

    save_message(
        request.session_id,
        "user",
        request.message
    )

    save_message(
        request.session_id,
        "assistant",
        reply
    )

    return {
        "reply": reply
    }


# Streaming Mentor Responses

@app.post("/mentor/stream")
def mentor_stream(request: MentorMessage):

    mentor = mentor_sessions.get(
        request.session_id
    )

    if mentor is None:

        raise HTTPException(
            404,
            "Session not found."
        )

    def generate():

        answer = ""

        for text in mentor.stream_ask(
            request.message
        ):

            answer += text

            yield text

        save_message(
            request.session_id,
            "user",
            request.message
        )

        save_message(
            request.session_id,
            "assistant",
            answer
        )

    return StreamingResponse(
        generate(),
        media_type="text/plain",
        headers={
            "Cache-Control": "no-cache",
            "X-Accel-Buffering": "no"
        }
    )


# Research Library

@app.get("/library")
def library():

    return {
        "papers": get_library()
    }


# Resume Previous Learning Session

@app.get("/library/resume/{session_id}")
def resume_learning(session_id: str):

    session = get_session(session_id)

    if session is None:

        raise HTTPException(
            404,
            "Session not found."
        )

    file_path = Path(
        session["file_path"]
    )

    if not file_path.is_file():

        raise HTTPException(
            404,
            "Saved PDF not found."
        )

    history = get_messages(
        session_id
    )

    if session_id not in mentor_sessions:

        index, chunks = load_or_create_index(
            file_path
        )

        mentor = ConversationalRAG(
            chunks,
            index
        )

        mentor.history = history

        mentor_sessions[session_id] = mentor

    return {
        "session_id": session_id,
        "title": session["title"],
        "messages": history,
        "pdf_url": f"/library/pdf/{session_id}"
    }


# Retrieve Saved PDF

@app.get("/library/pdf/{session_id}")
def view_saved_pdf(session_id: str):

    session = get_session(session_id)

    if session is None:

        raise HTTPException(
            404,
            "Paper not found."
        )

    file_path = Path(
        session["file_path"]
    ).resolve()

    folder = Path(
        "saved_papers"
    ).resolve()

    if not file_path.is_relative_to(folder):

        raise HTTPException(
            403,
            "Invalid PDF path."
        )

    if not file_path.is_file():

        raise HTTPException(
            404,
            "PDF not found."
        )

    return FileResponse(
        file_path,
        media_type="application/pdf"
    )


# Save Quiz Results

@app.post("/quiz/save")
def store_quiz(request: QuizResult):

    if get_session(request.session_id) is None:

        raise HTTPException(
            404,
            "Session not found."
        )

    if request.total <= 0:

        raise HTTPException(
            400,
            "Invalid quiz."
        )

    if not 0 <= request.score <= request.total:

        raise HTTPException(
            400,
            "Invalid score."
        )

    if len(request.results) != request.total:

        raise HTTPException(
            400,
            "Incomplete quiz."
        )

    quiz_id = save_quiz(
        request.session_id,
        request.score,
        request.total,
        json.dumps(request.results)
    )

    return {
        "success": True,
        "quiz_id": quiz_id
    }


# Retrieve Quiz History

@app.get("/quiz/history/{session_id}")
def quiz_history(session_id: str):

    if get_session(session_id) is None:

        raise HTTPException(
            404,
            "Session not found."
        )

    return {
        "quizzes": get_quizzes(session_id)
    }


# Learning Analytics Dashboard

@app.get("/dashboard")
def dashboard():

    return get_dashboard()
