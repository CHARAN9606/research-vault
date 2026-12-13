import re
from sklearn.feature_extraction.text import TfidfVectorizer


def generate_summary(text, sentence_count=5):

    # Split text into individual sentences
    sentences = re.split(r'(?<=[.!?])\s+', text)

    # Remove very short sentences
    sentences = [
        sentence.strip()
        for sentence in sentences
        if len(sentence.split()) >= 8
    ]

    if not sentences:
        return "Not enough readable text to generate a summary."

    if len(sentences) <= sentence_count:
        return " ".join(sentences)

    # Convert sentences into TF-IDF vectors
    vectorizer = TfidfVectorizer(
        stop_words="english",
        max_features=3000
    )

    try:
        matrix = vectorizer.fit_transform(sentences)
    except ValueError:
        return "Unable to generate a summary from this text."

    # Calculate sentence importance
    scores = matrix.sum(axis=1).A1

    # Select the most important sentences
    ranked_indices = scores.argsort()[-sentence_count:]

    # Preserve the original sentence order
    selected_indices = sorted(ranked_indices)

    summary = [
        sentences[index]
        for index in selected_indices
    ]

    return " ".join(summary)