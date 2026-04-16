import streamlit as st
from recommend import chat_recommend
from chatbot import chatbot_interface

st.set_page_config(page_title="Semantic Book Recommendation System", layout="wide")

# -----------------------------
# Permanent Full-Screen Library Background
# -----------------------------
library_bg = "https://images.unsplash.com/photo-1507842217343-583bb7270b66?auto=format&fit=crop&w=1400&q=80"
text_color = "#ff3333"  # red text for visibility

st.markdown(f"""
<style>
/* Full screen background image */
body::before {{
    content: "";
    position: fixed;
    top: 0;
    left: 0;
    width: 100%;
    height: 100%;
    background-image: url('{library_bg}');
    background-size: cover;
    background-position: center;
    background-repeat: no-repeat;
    z-index: -1;
    filter: brightness(0.65); /* makes text readable */
}}

/* General text */
body {{
    color: {text_color};
    font-family: 'Poppins', sans-serif;
}}
h2,h3 {{
    color: {text_color};
    text-shadow: 1px 1px 5px #000000;
}}
</style>
""", unsafe_allow_html=True)

# -----------------------------
# Step 1: Enter Name
# -----------------------------
if "name" not in st.session_state:
    st.session_state.name = ""

if st.session_state.name == "":
    st.title("Welcome to Semantic Book Recommendation System!")
    st.write("Please enter your Name:")
    name_input = st.text_input("", "")
    if st.button("Next") and name_input.strip():
        st.session_state.name = name_input.strip()
    st.stop()

name = st.session_state.name
st.markdown(f"<h2>Good Afternoon, {name}! 🌟</h2>", unsafe_allow_html=True)

# -----------------------------
# Tabs: Genre Recommendations & Chatbot
# -----------------------------
tab1, tab2 = st.tabs(["🎯 Genre Recommendations", "💬 Chat with AI"])

# --- Genre Tab ---
with tab1:
    genres = [
        "Art","Biography","Business","Chick Lit","Children's","Christian","Classics","Comics",
        "Contemporary","Cookbooks","Crime","Ebooks","Fantasy","Fiction","Gay and Lesbian",
        "Graphic Novels","Historical Fiction","History","Horror","Humor and Comedy","Manga",
        "Memoir","Music","Mystery","Nonfiction","Paranormal","Philosophy","Poetry","Psychology",
        "Religion","Romance","Science","Science Fiction","Self Help","Suspense","Spirituality",
        "Sports","Thriller","Travel","Young Adult"
    ]
    selected_genre = st.selectbox("Choose your favorite genre:", genres)
    ai_msg, rec_books = chat_recommend(selected_genre)
    st.markdown(f"<h3>{ai_msg}</h3>", unsafe_allow_html=True)

    # Netflix-style carousel with left overlay description
    st.markdown('<div class="carousel-container">', unsafe_allow_html=True)
    for idx, b in rec_books.iterrows():
        st.markdown(f"""
        <div class='book-card'>
            <a href="{b['goodreads_link']}" target="_blank">
                <img src="{b['cover_url']}">
                <div class='overlay'>
                    <h4>{b['title']}</h4>
                    <p>{b['description'][:150]}...</p>
                </div>
            </a>
        </div>
        """, unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)

    st.markdown("""
    <style>
    .carousel-container {
      display: flex;
      overflow-x: auto;
      padding: 20px;
      scroll-behavior: smooth;
    }
    .book-card {
      margin: 10px;
      border-radius: 10px;
      position: relative;
      transition: transform 0.4s;
      min-width: 200px;
      box-shadow: 0 10px 20px rgba(0,0,0,0.5);
      background: linear-gradient(135deg, rgba(0,0,0,0.7), rgba(50,50,50,0.7));
    }
    .book-card img {
      border-radius: 10px;
      width: 200px;
      height: 300px;
      object-fit: cover;
    }
    .book-card:hover {
      transform: scale(1.08);
      z-index: 5;
    }
    .overlay {
      position: absolute;
      top: 0;
      left: 0;  /* description stays on left */
      background: rgba(0,0,0,0.85);
      color: #ff3333;
      width: 250px;
      height: 100%;
      padding: 15px;
      border-radius: 10px 0 0 10px;
      opacity: 0;
      transition: opacity 0.3s, transform 0.3s;
      text-align: left;
    }
    .book-card:hover .overlay {
      opacity: 1;
      transform: translateX(0);
    }
    .overlay h4 {
      font-family: 'Poppins', sans-serif;
      margin-bottom: 10px;
    }
    .overlay p {
      font-size: 13px;
      line-height: 1.2em;
    }
    </style>
    """, unsafe_allow_html=True)

# --- Chat Tab ---
with tab2:
    st.markdown(f"<h3>AI Chatbot Interaction with {name}</h3>", unsafe_allow_html=True)
    chatbot_interface(name)