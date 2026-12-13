import streamlit as st

from src.database import initialize_database
from src.paper_manager import get_all_papers, update_paper_status

initialize_database()

st.title("📖 Reading Tracker")

st.write("Track your research reading progress.")

st.divider()

papers = get_all_papers()

if not papers:

    st.info("No research papers available.")

else:

    for paper in papers:

        paper_id, title, author, topic, status, uploaded_at = paper

        with st.expander(title):

            st.write("Author:", author)
            st.write("Topic:", topic)

            new_status = st.selectbox(
                "Reading Status",
                ["Unread", "Reading", "Completed"],
                index=["Unread", "Reading", "Completed"].index(status),
                key=f"status_{paper_id}"
            )

            if st.button("Update Status", key=f"update_{paper_id}"):

                update_paper_status(paper_id, new_status)

                st.success("Reading status updated!")

                st.rerun()