import requests
import time

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL_NAME = "gemma3:latest"

MAX_SECTION_LENGTH = 3000


def generate_simple_summary(abstract, conclusion):

    # Limit input length to reduce processing time
    abstract = abstract[:MAX_SECTION_LENGTH] if abstract else ""
    conclusion = conclusion[:MAX_SECTION_LENGTH] if conclusion else ""

    prompt = f"""
You are an accurate academic research assistant.

Your task is to explain a research paper in simple English.

IMPORTANT SOURCE RULES:
- Use ONLY the information in the provided Abstract and Conclusion.
- Do not use outside knowledge.
- Do not invent facts, numbers, experiments, datasets, methods or results.
- Do not assume information that is not explicitly stated.
- If a section cannot be supported by the provided text,
  write exactly:
  "Not specified in the provided sections."
- Never write "Not available" as a substitute.
- Do not fill missing information using guesses.
- Every factual statement must be supported by the provided text.

ABSTRACT:
{abstract if abstract else "Not specified in the provided sections."}

CONCLUSION:
{conclusion if conclusion else "Not specified in the provided sections."}

Create exactly these five sections:

1. Research Problem
2. Objective
3. Methodology
4. Key Findings
5. Conclusion

Writing instructions:
- Use simple English suitable for university students.
- Write 1-2 concise sentences per section.
- Do not repeat information across sections.
- Do not include an introduction, greeting, or extra commentary.
- Use only the five requested section headings.
- Return plain text without Markdown formatting.
- Avoid repeating information.
- Preserve important technical terms and explain them simply.
- Do not include information about the paper that is not supported by the sources.
- Keep the summary concise.

Return only the five sections.
"""

    payload = {
        "model": MODEL_NAME,
        "prompt": prompt,
        "stream": False,
        "options": {
            "temperature": 0.1,
            "num_predict": 400,
            "num_ctx": 4096
        }
    }

    try:
        start_time = time.time()

        response = requests.post(
            OLLAMA_URL,
            json=payload,
            timeout=300
        )

        response.raise_for_status()

        result = response.json()

        end_time = time.time()

        generation_time = end_time - start_time

        print(
            f"Summary generation time: "
            f"{generation_time:.2f} seconds"
        )

        return result["response"].strip()

    except requests.exceptions.ConnectionError:
        raise Exception(
            "Could not connect to Ollama. "
            "Please make sure Ollama is running."
        )

    except requests.exceptions.Timeout:
        raise Exception(
            "Summary generation timed out. "
            "Please try again."
        )

    except requests.exceptions.RequestException as error:
        raise Exception(f"Ollama request failed: {error}")
