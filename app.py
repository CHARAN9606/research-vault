import streamlit as st

from src.database import initialize_database
from src.pdf_handler import save_pdf, extract_pdf_text
from src.paper_manager import add_paper, get_dashboard_stats

# Initialize database
initialize_database()

# Page configuration
st.set_page_config(
    page_title="ResearchVault",
    page_icon="📚",
    layout="wide"
)

# Homepage
st.title("📚 ResearchVault")
st.subheader("Your research, organized. Your knowledge, connected.")

st.write(
    "A centralized workspace to organize research papers, "
    "manage notes, explore topics, and track reading progress."
)

st.divider()

# Dashboard statistics
st.header("Research Dashboard")

stats = get_dashboard_stats()

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("Total Papers", stats["total_papers"])

with col2:
    st.metric("Research Topics", stats["total_topics"])

with col3:
    st.metric("Currently Reading", stats["reading_papers"])

with col4:
    st.metric("Completed Papers", stats["completed_papers"])

st.divider()

# Paper upload section
st.header("Upload a Research Paper")

uploaded_file = st.file_uploader(
    "Choose a PDF file",
    type=["pdf"]
)

if uploaded_file is not None:

    title = st.text_input("Paper Title")
    author = st.text_input("Author")
    topic = st.text_input("Research Topic")

    if st.button("Upload Paper"):

        if not title.strip():
            st.error("Please enter the paper title.")

        else:
            file_path = save_pdf(uploaded_file)

            add_paper(
                title,
                author,
                file_path,
                topic
            )

            st.success("Research paper uploaded successfully!")

            # Extract PDF text
            extracted_text = extract_pdf_text(file_path)

            st.write("Extracted text preview:")

            st.text_area(
                "PDF Content",
                extracted_text[:2000],
                height=200
            )

st.divider()

st.info("Your research workspace is ready!")