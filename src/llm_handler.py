import requests

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL_NAME = "gemma3:latest"


def generate_simple_summary(abstract, conclusion):

    prompt = f"""
You are an academic research assistant helping university students
understand research papers.

Use the following extracted sections to create a summary in simple English.

ABSTRACT:
{abstract if abstract else "Not available"}

CONCLUSION:
{conclusion if conclusion else "Not available"}

Create exactly five sections:

1. Research Problem
2. Objective
3. Methodology
4. Key Findings
5. Conclusion

Instructions:
- Use simple English.
- Write 2-3 sentences per section.
- Avoid repeating information.
- Do not invent facts.
- Use only the information provided.
- If information is missing, write "Not specified in the provided sections."
- Do not assume details about experiments, datasets or results.

Return all five sections.
"""

    payload = {
        "model": MODEL_NAME,
        "prompt": prompt,
        "stream": False,
        "options": {
            "temperature": 0.2
        }
    }

    response = requests.post(
        OLLAMA_URL,
        json=payload,
        timeout=300
    )

    response.raise_for_status()

    return response.json()["response"].strip()