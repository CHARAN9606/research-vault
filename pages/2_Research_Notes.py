import streamlit as st

from src.database import initialize_database
from src.paper_manager import get_all_papers, add_note, get_notes

initialize_database()

st.title("📝 Research Notes")

st.write("Create and manage notes associated with your research papers.")

st.divider()

papers = get_all_papers()

if not papers:

    st.info("Upload a research paper before creating notes.")

else:

    paper_options = {
        f"{paper[1]} (ID: {paper[0]})": paper[0]
        for paper in papers
    }

    selected_paper = st.selectbox(
        "Select a research paper",
        list(paper_options.keys())
    )

    paper_id = paper_options[selected_paper]

    st.subheader("Add a New Note")

    note_content = st.text_area(
        "Write your research notes",
        placeholder="Record important findings, ideas, observations..."
    )

    if st.button("Save Note"):

        if note_content.strip():

            add_note(paper_id, note_content.strip())

            st.success("Note saved successfully!")

            st.rerun()

        else:

            st.warning("Please enter some text before saving.")

    st.divider()

    st.subheader("Saved Notes")

    notes = get_notes(paper_id)

    if not notes:

        st.info("No notes available for this paper.")

    else:

        for note in notes:

            note_id, content, created_at = note

            with st.expander(f"Note #{note_id}"):

                st.write(content)
                st.caption(f"Created: {created_at}")