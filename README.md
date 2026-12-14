\# ResearchVault



\### Your research, organized. Your knowledge, connected.



ResearchVault is an AI-powered research paper management application designed to help students and researchers organize academic papers, manage research notes, explore topics, and track reading progress in one centralized workspace.



\## Problem Statement



Students and researchers often struggle to manage growing collections of research papers, notes, and references. Scattered documents and disconnected notes make it difficult to retrieve information, track reading progress, and connect ideas across different research papers.



ResearchVault addresses this problem by providing a centralized platform for organizing and understanding research materials.



\## ✨ Features



\- \*\*PDF Upload:\*\* Upload and store academic research papers.

\- \*\*Paper Library:\*\* View and manage uploaded research papers.

\- \*\*Topic Organization:\*\* Group research papers by topics.

\- \*\*Research Notes:\*\* Create and manage personal notes linked to papers.

\- \*\*Reading Tracker:\*\* Track reading progress using Unread, Reading, and Completed statuses.

\- \*\*Search:\*\* Find papers using titles, authors, and topics.

\- \*\*AI-Powered Summarization:\*\* Generate simple-English summaries using a locally running language model.



\## 🛠️ Technology Stack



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



\## 📁 Project Structure



```text

research-vault/

│

├── app.py

├── requirements.txt

├── README.md

├── .gitignore

│

├── pages/

│   ├── 1\_Paper\_Library.py

│   ├── 2\_Research\_Notes.py

│   ├── 3\_Topics.py

│   ├── 4\_Reading\_Tracker.py

│   ├── 5\_Search.py

│   └── 6\_AI\_Summary.py

│

├── src/

│   ├── \_\_init\_\_.py

│   ├── database.py

│   ├── pdf\_handler.py

│   ├── paper\_manager.py

│   ├── llm\_handler.py

│   └── section\_extractor.py

│

├── database/

├── uploads/

├── assets/

└── tests/

```



\## ⚙️ Installation and Setup



\### 1. Clone the repository



```bash

git clone YOUR\_GITHUB\_REPOSITORY\_URL

cd research-vault

```



\### 2. Create a virtual environment



```bash

python -m venv venv

```



\### 3. Activate the environment



Windows:



```bash

venv\\Scripts\\activate

```



\### 4. Install dependencies



```bash

pip install -r requirements.txt

```



\### 5. Install Ollama



Install Ollama from its official website:



https://ollama.com/



\### 6. Download the AI model



```bash

ollama pull gemma3:latest

```



Ensure Ollama is running locally.



\### 7. Run the application



```bash

streamlit run app.py

```



The application will open in your browser.



\## 🤖 AI Summarization



ResearchVault uses a locally running Gemma 3 model through Ollama to generate simple-English research paper summaries.



Each summary is organized into five sections:



1\. Research Problem

2\. Objective

3\. Methodology

4\. Key Findings

5\. Conclusion



The summarizer uses extracted Abstract and Conclusion text as its source material and is instructed not to invent missing information.



\## 🔮 Future Enhancements



\- Visual connections between related research papers.

\- Improved PDF section extraction.

\- Advanced semantic search.

\- Research paper recommendation system.

\- Exportable research notes and summaries.



\## 🎯 Project Vision



ResearchVault aims to make academic research more organized, accessible, and understandable by bringing research papers, notes, topics, and AI-powered insights together in one workspace.

