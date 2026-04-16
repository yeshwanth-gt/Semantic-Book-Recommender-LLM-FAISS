import pandas as pd
import numpy as np
import faiss
from sentence_transformers import SentenceTransformer
import os

# Load dataset & embeddings
books = pd.read_csv("books_clean.csv")
embeddings = np.load("embeddings.npy")
index = faiss.read_index("books.index")
model = SentenceTransformer("all-MiniLM-L6-v2")

# Add Goodreads links + placeholder posters
books['goodreads_link'] = books['title'].apply(lambda x: f"https://www.goodreads.com/search?q={x.replace(' ','+')}") 
books['cover_url'] = books['title'].apply(lambda x: f"https://covers.openlibrary.org/b/title/{x}-L.jpg") 

def chat_recommend(query, k=10):
    q_emb = model.encode([query])
    D, I = index.search(q_emb, k)
    try:
        recommended_books = books.iloc[I[0]].copy()
    except IndexError:
        recommended_books = books.sample(5)
    return f"Here are some books related to '{query}':", recommended_books