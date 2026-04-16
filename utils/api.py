# utils/api.py
import requests
import urllib.parse

def get_book_cover(title, author):
    """
    Tries OpenLibrary first, then Google Books. Returns a cover URL or None.
    """
    # OpenLibrary
    try:
        query = urllib.parse.quote(f"{title} {author}")
        url = f"https://openlibrary.org/search.json?title={query}&limit=1"
        res = requests.get(url, timeout=5).json()
        if res.get("docs"):
            cover_id = res["docs"][0].get("cover_i")
            if cover_id:
                return f"https://covers.openlibrary.org/b/id/{cover_id}-L.jpg"
    except:
        pass

    # Google Books fallback
    try:
        url = f"https://www.googleapis.com/books/v1/volumes?q={urllib.parse.quote(title)}+inauthor:{urllib.parse.quote(author)}"
        res = requests.get(url, timeout=5).json()
        if "items" in res:
            img = res["items"][0]["volumeInfo"].get("imageLinks", {}).get("thumbnail")
            if img:
                return img.replace("&edge=curl","")
    except:
        pass

    # Placeholder
    return "https://via.placeholder.com/180x280?text=No+Cover"

def get_goodreads_link(title, author):
    """
    Returns Goodreads search URL for the book.
    """
    query = urllib.parse.quote(f"{title} {author}")
    return f"https://www.goodreads.com/search?q={query}"