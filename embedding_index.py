import pandas as pd
import numpy as np
import faiss
from sentence_transformers import SentenceTransformer

# Load Kaggle dataset (adjust filename if needed)
books = pd.read_csv("llm books/books.csv")  # or books.tsv, depending on your file

# Keep useful columns (adjust if dataset has different headers)
books = books[['title', 'authors', 'description', 'image_url']].dropna()

# Load embedding model
model = SentenceTransformer("all-MiniLM-L6-v2")

# Generate embeddings
embeddings = model.encode(books['description'].tolist(), convert_to_numpy=True)

# Build FAISS index
index = faiss.IndexFlatL2(embeddings.shape[1])
index.add(embeddings)

# Save index + cleaned dataset
faiss.write_index(index, "books.index")
books.to_csv("books_clean.csv", index=False)

print("✅ Embedding index created successfully with Kaggle dataset + posters!")