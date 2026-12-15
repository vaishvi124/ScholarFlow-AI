
from contextlib import closing
from database.db import get_connection


def save_paper(paper_id, title, file_path,
               doi=None, pdf_url=None):

    with closing(get_connection()) as conn:
        with conn:
            conn.execute("""
                INSERT INTO papers
                (id, title, doi, pdf_url, file_path)
                VALUES (?, ?, ?, ?, ?)
                ON CONFLICT(id) DO UPDATE SET
                    title = excluded.title,
                    file_path = excluded.file_path,
                    doi = COALESCE(excluded.doi, papers.doi),
                    pdf_url = COALESCE(
                        excluded.pdf_url, papers.pdf_url
                    )
            """, (paper_id, title, doi, pdf_url, file_path))


def save_session(session_id, paper_id):

    with closing(get_connection()) as conn:
        with conn:
            conn.execute("""
                INSERT INTO sessions (id, paper_id)
                VALUES (?, ?)
            """, (session_id, paper_id))


def save_message(session_id, role, content):

    with closing(get_connection()) as conn:
        with conn:
            conn.execute("""
                INSERT INTO messages
                (session_id, role, content)
                VALUES (?, ?, ?)
            """, (session_id, role, content))

            conn.execute("""
                UPDATE sessions
                SET updated_at = CURRENT_TIMESTAMP
                WHERE id = ?
            """, (session_id,))


def get_messages(session_id):

    with closing(get_connection()) as conn:
        rows = conn.execute("""
            SELECT role, content
            FROM messages
            WHERE session_id = ?
            ORDER BY id
        """, (session_id,)).fetchall()

        return [dict(row) for row in rows]


def get_library():

    with closing(get_connection()) as conn:
        rows = conn.execute("""
            SELECT
                papers.id AS paper_id,
                papers.title,
                papers.doi,
                papers.pdf_url,
                sessions.id AS session_id,
                sessions.updated_at
            FROM papers
            JOIN sessions
                ON papers.id = sessions.paper_id
            ORDER BY sessions.updated_at DESC
        """).fetchall()

        return [dict(row) for row in rows]


def get_session(session_id):

    with closing(get_connection()) as conn:
        row = conn.execute("""
            SELECT
                sessions.id AS session_id,
                papers.*
            FROM sessions
            JOIN papers
                ON sessions.paper_id = papers.id
            WHERE sessions.id = ?
        """, (session_id,)).fetchone()

        return dict(row) if row else None
def save_quiz(session_id, score, total, results):

    with closing(get_connection()) as conn:
        with conn:
            cursor = conn.execute("""
                INSERT INTO quizzes
                (session_id, score, total, results)
                VALUES (?, ?, ?, ?)
            """, (session_id, score, total, results))

            return cursor.lastrowid


def get_quizzes(session_id):

    with closing(get_connection()) as conn:
        rows = conn.execute("""
            SELECT *
            FROM quizzes
            WHERE session_id = ?
            ORDER BY id DESC
        """, (session_id,)).fetchall()

        return [dict(row) for row in rows]
def get_dashboard():

    with closing(get_connection()) as conn:

        papers = conn.execute("""
            SELECT COUNT(*) FROM papers
        """).fetchone()[0]

        sessions = conn.execute("""
            SELECT COUNT(*) FROM sessions
        """).fetchone()[0]

        stats = conn.execute("""
            SELECT
                COUNT(*) AS quizzes,
                COALESCE(SUM(score), 0) AS correct,
                COALESCE(SUM(total), 0) AS questions
            FROM quizzes
        """).fetchone()

        history = conn.execute("""
            SELECT
                papers.title,
                quizzes.score,
                quizzes.total,
                quizzes.created_at
            FROM quizzes
            JOIN sessions
                ON quizzes.session_id = sessions.id
            JOIN papers
                ON sessions.paper_id = papers.id
            ORDER BY quizzes.id DESC
        """).fetchall()

        accuracy = (
            round(stats["correct"] / stats["questions"] * 100, 1)
            if stats["questions"] else 0
        )

        return {
            "papers": papers,
            "sessions": sessions,
            "quizzes": stats["quizzes"],
            "correct": stats["correct"],
            "questions": stats["questions"],
            "accuracy": accuracy,
            "history": [dict(row) for row in history]
        }