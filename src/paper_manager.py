from src.database import get_connection


def add_paper(title, author, file_path, topic):

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute(
        """
        INSERT INTO papers (title, author, file_path, topic)
        VALUES (?, ?, ?, ?)
        """,
        (title, author, file_path, topic)
    )

    connection.commit()
    connection.close()
def get_all_papers():

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT id, title, author, topic, status, uploaded_at
        FROM papers
        ORDER BY uploaded_at DESC
    """)

    papers = cursor.fetchall()

    connection.close()

    return papers
def update_paper_status(paper_id, status):

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute(
        """
        UPDATE papers
        SET status = ?
        WHERE id = ?
        """,
        (status, paper_id)
    )

    connection.commit()
    connection.close()

def add_note(paper_id, content):

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute(
        """
        INSERT INTO notes (paper_id, content)
        VALUES (?, ?)
        """,
        (paper_id, content)
    )

    connection.commit()
    connection.close()


def get_notes(paper_id):

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute(
        """
        SELECT id, content, created_at
        FROM notes
        WHERE paper_id = ?
        ORDER BY created_at DESC
        """,
        (paper_id,)
    )

    notes = cursor.fetchall()

    connection.close()

    return notes

def search_papers(keyword):

    connection = get_connection()
    cursor = connection.cursor()

    search_term = f"%{keyword}%"

    cursor.execute(
        """
        SELECT id, title, author, topic, status, uploaded_at
        FROM papers
        WHERE title LIKE ?
           OR author LIKE ?
           OR topic LIKE ?
        ORDER BY uploaded_at DESC
        """,
        (search_term, search_term, search_term)
    )

    results = cursor.fetchall()

    connection.close()

    return results

def get_dashboard_stats():

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("SELECT COUNT(*) FROM papers")
    total_papers = cursor.fetchone()[0]

    cursor.execute(
        "SELECT COUNT(*) FROM papers WHERE status = 'Completed'"
    )
    completed_papers = cursor.fetchone()[0]

    cursor.execute(
        "SELECT COUNT(*) FROM papers WHERE status = 'Reading'"
    )
    reading_papers = cursor.fetchone()[0]

    cursor.execute(
        "SELECT COUNT(DISTINCT topic) FROM papers "
        "WHERE topic IS NOT NULL AND TRIM(topic) != ''"
    )
    total_topics = cursor.fetchone()[0]

    connection.close()

    return {
        "total_papers": total_papers,
        "completed_papers": completed_papers,
        "reading_papers": reading_papers,
        "total_topics": total_topics
    }

def get_paper_file_path(paper_id):

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute(
        "SELECT file_path FROM papers WHERE id = ?",
        (paper_id,)
    )

    result = cursor.fetchone()

    connection.close()

    return result[0] if result else None