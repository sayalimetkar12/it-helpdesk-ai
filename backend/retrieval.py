
import json
from pathlib import Path
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


# Load the knowledge base
BASE_DIR = Path(__file__).resolve().parent

with open(BASE_DIR / "knowledge_base.json", "r", encoding="utf-8") as file:
    knowledge_base = json.load(file)


# Prepare article text
documents = []

for article in knowledge_base:
    document = article["title"] + " " + article["category"] + " " + article["content"]
    documents.append(document)


# Convert text into numerical vectors
vectorizer = TfidfVectorizer(stop_words="english")
document_vectors = vectorizer.fit_transform(documents)



def retrieve_article(query: str, top_k: int = 3, threshold: float = 0.20):
    """
    Retrieve only relevant knowledge-base articles.
    """

    query_vector = vectorizer.transform([query])

    scores = cosine_similarity(query_vector, document_vectors)[0]

    ranked_indices = scores.argsort()[::-1]

    results = []

    for index in ranked_indices:

        # Ignore irrelevant articles
        if scores[index] < threshold:
            continue

        article = knowledge_base[index]

        results.append({
            "id": article["id"],
            "title": article["title"],
            "category": article["category"],
            "content": article["content"],
            "similarity_score": round(float(scores[index]), 3)
        })

        if len(results) == top_k:
            break

    return results

    """
    Find the most relevant knowledge-base articles.
    """

    query_vector = vectorizer.transform([query])

    scores = cosine_similarity(query_vector, document_vectors)[0]

    ranked_indices = scores.argsort()[::-1][:top_k]

    results = []

    for index in ranked_indices:
        article = knowledge_base[index]

        results.append({
            "id": article["id"],
            "title": article["title"],
            "category": article["category"],
            "content": article["content"],
            "similarity_score": round(float(scores[index]), 3)
        })

    return results
