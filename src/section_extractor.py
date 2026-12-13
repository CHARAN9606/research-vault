import re


ABSTRACT_KEYWORDS = [
    "abstract",
    "summary",
    "executive summary"
]

CONCLUSION_KEYWORDS = [
    "conclusion",
    "conclusions",
    "concluding remarks",
    "final remarks",
    "summary and conclusion",
    "discussion and conclusion",
    "closing remarks"
]

STOP_KEYWORDS = [
    "keywords",
    "index terms",
    "introduction",
    "references",
    "bibliography",
    "acknowledgements",
    "acknowledgments",
    "appendix"
]


def find_section(text, keywords, stop_keywords):
    lines = text.splitlines()

    start_index = None

    for i, line in enumerate(lines):
        heading = re.sub(r'^\s*\d+(?:\.\d+)*\.?\s*', '', line)
        heading = re.sub(r'[:\s]+$', '', heading).strip().lower()

        if heading in keywords:
            start_index = i + 1
            break

    if start_index is None:
        return ""

    section_lines = []

    for line in lines[start_index:]:
        heading = re.sub(r'^\s*\d+(?:\.\d+)*\.?\s*', '', line)
        heading = re.sub(r'[:\s]+$', '', heading).strip().lower()

        if heading in stop_keywords:
            break

        section_lines.append(line)

    return "\n".join(section_lines).strip()


def extract_sections(text):

    abstract = find_section(
        text,
        ABSTRACT_KEYWORDS,
        STOP_KEYWORDS
    )

    conclusion = find_section(
        text,
        CONCLUSION_KEYWORDS,
        ["references", "bibliography", "acknowledgements",
         "acknowledgments", "appendix"]
    )

    return {
        "abstract": abstract,
        "conclusion": conclusion
    }