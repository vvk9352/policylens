from naive.chunker import chunks
from sentence_transformers import SentenceTransformer

model = SentenceTransformer("BAAI/bge-small-en-v1.5")

embeddings = []
for chunk in chunks:
    embedding = model.encode(chunk["text"])
    embeddings.append(embedding)

print(len(embeddings))
print(len(embeddings[0]))