import streamlit as st

from src.database import initialize_database
from src.paper_manager import search_papers

initialize_database()

st.title("🔎 Search Research Papers")

st.write("Find papers by title, author, or research topic.")

st.divider()

keyword = st.text_input(
    "Enter your search keyword",
    placeholder="Example: Transformer, Vaswani, NLP"
)

if keyword.strip():

    results = search_papers(keyword.strip())

    st.write(f"Found {len(results)} paper(s).")

    if results:

        for paper in results:

            paper_id, title, author, topic, status, uploaded_at = paper

            with st.expander(title):

                st.write("**Author:**", author)
                st.write("**Topic:**", topic)
                st.write("**Status:**", status)
                st.write("**Uploaded:**", uploaded_at)

    else:

        st.warning("No matching research papers found.")

else:

    st.info("Enter a keyword to search your research library.")