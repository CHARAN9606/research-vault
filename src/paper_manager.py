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