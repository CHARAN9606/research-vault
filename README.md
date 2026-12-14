# ResearchVault

### Your research, organized. Your knowledge, connected.

ResearchVault is an AI-powered research paper management application designed to help students and researchers organize academic papers, manage research notes, explore topics, and track reading progress in one centralized workspace.

## Problem Statement

Students and researchers often struggle to manage growing collections of research papers, notes, and references. Scattered documents and disconnected notes make it difficult to retrieve information, track reading progress, and connect ideas across different research papers.

ResearchVault addresses this problem by providing a centralized platform for organizing and understanding research materials.

## ✨ Features

- **PDF Upload:** Upload and store academic research papers.
- **Paper Library:** View and manage uploaded research papers.
- **Topic Organization:** Group research papers by topics.
- **Research Notes:** Create and manage personal notes linked to papers.
- **Reading Tracker:** Track reading progress using Unread, Reading, and Completed statuses.
- **Search:** Find papers using titles, authors, and topics.
- **AI-Powered Summarization:** Generate simple-English summaries using a locally running language model.

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | User interface |
| SQLite | Database |
| PyMuPDF | PDF text extraction |
| Ollama | Local AI model runtime |
| Gemma 3 | Research paper summarization |
| Pandas | Data handling |
| Plotly | Data visualization |

## 📁 Project Structure

```text
research-vault/
│
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── pages/
│   ├── 1_Paper_Library.py
│   ├── 2_Research_Notes.py
│   ├── 3_Topics.py
│   ├── 4_Reading_Tracker.py
│   ├── 5_Search.py
│   └── 6_AI_Summary.py
│
├── src/
│   ├── __init__.py
│   ├── database.py
│   ├── pdf_handler.py
│   ├── paper_manager.py
│   ├── llm_handler.py
│   └── section_extractor.py
│
├── database/
├── uploads/
├── assets/
└── tests/
```

## ⚙️ Installation and Setup

### System Requirements

- Windows, macOS, or Linux.
- Python 3.9 or later.
- Internet connection for initial setup and model download.
- Sufficient RAM and processing power to run Gemma 3 locally.
- Ollama installed and running for AI summarization.

### 1. Clone the repository

```bash
git clone https://github.com/CHARAN9606/research-vault.git
cd research-vault
```

Alternatively, download the repository as a ZIP file from GitHub and extract it.

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the virtual environment

**Windows PowerShell:**

```powershell
.\venv\Scripts\Activate.ps1
```

**Windows Command Prompt:**

```cmd
venv\Scripts\activate
```

**macOS / Linux:**

```bash
source venv/bin/activate
```

### 4. Install Python dependencies

```bash
pip install -r requirements.txt
```

### 5. Install Ollama

Download and install Ollama from its official website:

https://ollama.com/

Ollama is required for locally running the AI summarization feature.

### 6. Download the AI model

Open a terminal and run:

```bash
ollama pull gemma3:latest
```

Ensure that Ollama is running locally before using AI summarization.

### 7. Run the application

From the project directory, execute:

```bash
streamlit run app.py
```

The application will open in your default browser.

## 🤖 AI Summarization

ResearchVault uses a locally running Gemma 3 model through Ollama to generate simple-English research paper summaries.

Each summary is organized into five sections:

1. Research Problem
2. Objective
3. Methodology
4. Key Findings
5. Conclusion

The summarizer uses extracted Abstract and Conclusion text as its source material and is instructed not to invent missing information.

AI summarization runs locally, so Ollama and the Gemma 3 model must be installed separately.

## 💾 Data Storage

ResearchVault uses SQLite to store paper information and research notes.

- Database records are stored locally.
- Uploaded PDF files are stored in the project's uploads directory.
- Users can access their research materials through the application running on their computer.

The local database and uploaded files are not automatically synchronized across different computers.

## ☁️ Deployment Notes

ResearchVault can be deployed using Streamlit Community Cloud.

However, the cloud deployment has some limitations:

- The local Ollama installation is not automatically accessible from the cloud.
- AI summarization requires a separately configured AI service to work in the cloud.
- Local database and uploaded file persistence are not guaranteed in the cloud environment.

For the complete AI-powered experience, running ResearchVault locally is recommended.

## 🔮 Future Enhancements

- Visual connections between related research papers.
- Improved PDF section extraction.
- Advanced semantic search.
- Research paper recommendation system.
- Exportable research notes and summaries.

## 🎯 Project Vision

ResearchVault aims to make academic research more organized, accessible, and understandable by bringing research papers, notes, topics, and AI-powered insights together in one workspace.

---
## 🔮 Future Enhancements

- Visual connections between related research papers.
- Improved PDF section extraction.
- Advanced semantic search.
- Research paper recommendation system.
- Exportable research notes and summaries.
- **Cloud-Based AI Integration:** Enable AI-powered summarization on the deployed application using hosted language models, without requiring users to install Ollama locally.
- **Cloud Storage Integration:** Implement persistent cloud database and file storage for accessing research materials across devices.

**ResearchVault — Your research, organized. Your knowledge, connected.**