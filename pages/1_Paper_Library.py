import streamlit as st

from src.database import initialize_database
from src.paper_manager import get_all_papers

initialize_database()

st.title("📚 Research Paper Library")

st.write("Browse and manage your uploaded research papers.")

st.divider()

papers = get_all_papers()

if not papers:

    st.info("No research papers uploaded yet.")

else:

    st.write(f"Total papers: {len(papers)}")

    for paper in papers:

        paper_id, title, author, topic, status, uploaded_at = paper

        with st.expander(title):

            st.write("**Author:**", author)
            st.write("**Topic:**", topic)
            st.write("**Status:**", status)
            st.write("**Uploaded:**", uploaded_at)
            st.write("**Paper ID:**", paper_id)