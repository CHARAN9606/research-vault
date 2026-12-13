import streamlit as st

from src.database import initialize_database
from src.paper_manager import get_all_papers

initialize_database()

st.title("🏷️ Research Topics")

st.write("Explore your research papers by topic.")

st.divider()

papers = get_all_papers()

if not papers:

    st.info("Upload research papers to start organizing topics.")

else:

    topics = {}

    for paper in papers:

        paper_id, title, author, topic, status, uploaded_at = paper

        if topic and topic.strip():

            topics.setdefault(topic.strip(), []).append({
                "id": paper_id,
                "title": title,
                "author": author,
                "status": status
            })

    if not topics:

        st.info("No topics have been assigned to your papers.")

    else:

        st.metric("Total Topics", len(topics))

        for topic, topic_papers in sorted(topics.items()):

            with st.expander(f"📁 {topic} ({len(topic_papers)} papers)"):

                for paper in topic_papers:

                    st.write(f"**{paper['title']}**")
                    st.write(f"Author: {paper['author']}")
                    st.write(f"Status: {paper['status']}")
                    st.divider()