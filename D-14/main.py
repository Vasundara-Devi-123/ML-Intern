
from pathlib import Path
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Read knowledge file
text = Path("knowledge.txt").read_text(encoding="utf-8")

# Split into small chunks
documents = [
    paragraph.strip()
    for paragraph in text.split("\n\n")
    if paragraph.strip()
]

# Convert chunks into TF-IDF vectors
vectorizer = TfidfVectorizer()
document_vectors = vectorizer.fit_transform(documents)

print("Document Q&A system started!")
print("Type exit to stop.\n")

while True:
    question = input("Ask a question: ")

    if question.lower() == "exit":
        break

    question_vector = vectorizer.transform([question])

    similarities = cosine_similarity(
        question_vector,
        document_vectors
    )[0]

    best_index = similarities.argmax()

    if similarities[best_index] == 0:
        print("No relevant information found.")
    else:
        print("Retrieved information:")
        print(documents[best_index])

    print()
