import pandas as pd
import numpy as np
import faiss
from sentence_transformers import SentenceTransformer

print("Loading dataset...")
books = pd.read_csv("books.csv")
books = books[['title','authors','description']].dropna()

print("Loading embedding model...")
model = SentenceTransformer("all-MiniLM-L6-v2")

print("Generating embeddings...")
embeddings = model.encode(
    (books['title'] + " " + books['description']).tolist(),
    convert_to_numpy=True
)

print("Building FAISS index...")
index = faiss.IndexFlatL2(embeddings.shape[1])
index.add(embeddings)

print("Saving files...")
np.save("embeddings.npy", embeddings)
faiss.write_index(index, "books.index")
books.to_csv("books_clean.csv", index=False)

print("✅ Index built successfully")