from naive.embedder import model,embeddings
from naive.chunker import chunks

question = 'What is an AYUSH treatment?'
question_embedding = model.encode(question)

similarities = model.similarity(question_embedding, embeddings)
context = chunks[similarities.argmax()]
print(context)