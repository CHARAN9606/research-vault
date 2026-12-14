import re


ABSTRACT_KEYWORDS = [
    "abstract",
    "executive summary"
]

CONCLUSION_KEYWORDS = [
    "conclusion",
    "conclusions",
    "concluding remarks",
    "concluding discussion",
    "summary and conclusion",
    "discussion and conclusion",
    "final remarks",
    "closing remarks"
]

ABSTRACT_STOP_KEYWORDS = [
    "keywords",
    "index terms",
    "introduction",
    "author contributions",
    "acknowledgements",
    "acknowledgments",
    "references"
]

CONCLUSION_STOP_KEYWORDS = [
    "references",
    "bibliography",
    "acknowledgements",
    "acknowledgments",
    "appendix",
    "author contributions"
]

METADATA_MARKERS = [
    "equal contribution",
    "work performed while",
    "31st conference",
    "arxiv:",
    "https://github.com/",
    "github.com/",
    "code we used to train",
    "©"
]


def normalize_heading(line):
    line = line.strip().lower()

    line = re.sub(
        r"^\s*\d+(?:\.\d+)*\.?\s*",
        "",
        line
    )

    line = re.sub(r"[:\s]+$", "", line)

    return line.strip()


def clean_section_text(lines):
    cleaned_lines = []

    for line in lines:

        lower_line = line.lower()

        if any(marker in lower_line for marker in METADATA_MARKERS):
            break

        cleaned_lines.append(line)

    return "\n".join(cleaned_lines).strip()


def find_section(text, keywords, stop_keywords):

    lines = text.splitlines()

    start_index = None

    for i, line in enumerate(lines):

        heading = normalize_heading(line)

        if heading in keywords:
            start_index = i + 1
            break

    if start_index is None:
        return ""

    section_lines = []

    for line in lines[start_index:]:

        heading = normalize_heading(line)

        if heading in stop_keywords:
            break

        section_lines.append(line)

    return clean_section_text(section_lines)


def extract_sections(text):

    abstract = find_section(
        text,
        ABSTRACT_KEYWORDS,
        ABSTRACT_STOP_KEYWORDS
    )

    conclusion = find_section(
        text,
        CONCLUSION_KEYWORDS,
        CONCLUSION_STOP_KEYWORDS
    )

    return {
        "abstract": abstract,
        "conclusion": conclusion
    }
