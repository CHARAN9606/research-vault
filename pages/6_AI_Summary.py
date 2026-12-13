import streamlit as st

from src.paper_manager import get_all_papers, get_paper_file_path
from src.pdf_handler import extract_pdf_text
from src.section_extractor import extract_sections
from src.llm_handler import generate_simple_summary


st.set_page_config(
    page_title="AI Paper Summary",
    page_icon="🤖",
    layout="wide"
)

st.title("🤖 AI Research Paper Summary")

st.write(
    "Generate simple-English summaries using the Abstract "
    "and Conclusion sections of your research papers."
)

papers = get_all_papers()

if not papers:
    st.info("Upload a research paper before generating a summary.")
    st.stop()

paper_options = {
    paper[0]: paper[1]
    for paper in papers
}

selected_id = st.selectbox(
    "Select a research paper",
    options=list(paper_options.keys()),
    format_func=lambda paper_id: paper_options[paper_id]
)

if st.button("Extract Sections and Generate Summary"):

    try:
        file_path = get_paper_file_path(selected_id)

        if not file_path:
            st.error("Paper file path not found.")
            st.stop()

        with st.spinner("Extracting PDF text..."):
            paper_text = extract_pdf_text(file_path)

        if not paper_text.strip():
            st.error("No readable text found in this PDF.")
            st.stop()

        sections = extract_sections(paper_text)

        abstract = sections["abstract"]
        conclusion = sections["conclusion"]

        st.subheader("Extracted Research Sections")

        with st.expander("View Abstract"):
            if abstract:
                st.write(abstract)
            else:
                st.warning("Abstract section not found.")

        with st.expander("View Conclusion"):
            if conclusion:
                st.write(conclusion)
            else:
                st.warning("Conclusion section not found.")

        if not abstract and not conclusion:
            st.error(
                "Neither Abstract nor Conclusion was found. "
                "Summary generation has been stopped."
            )
            st.stop()

        with st.spinner("Gemma 3 is generating your summary..."):
            summary = generate_simple_summary(
                abstract,
                conclusion
            )

        st.success("Summary generated successfully!")

        st.subheader("Simple-English Summary")
        st.markdown(summary)

    except Exception as error:
        st.error(f"Could not generate summary: {error}")