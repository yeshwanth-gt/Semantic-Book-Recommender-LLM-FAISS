import streamlit as st
from recommend import chat_recommend
from utils.personalization import update_profile

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

def chatbot_interface(name):
    st.subheader("💬 Chat with your AI Recommender")
    user_query = st.text_input("Ask me about books or genres:", key="chat_input")

    if st.button("Send") and user_query.strip():
        ai_msg, rec_books = chat_recommend(user_query)
        st.session_state.chat_history.append({"sender":"user", "msg": user_query})
        st.session_state.chat_history.append({"sender":"ai", "msg": ai_msg})

        # Display chat
        for chat in st.session_state.chat_history:
            if chat["sender"] == "user":
                st.markdown(f"**You:** {chat['msg']}")
            else:
                st.markdown(f"**AI:** {chat['msg']}")

        # Show books
        st.markdown('<div class="scroll-container">', unsafe_allow_html=True)
        for idx, b in rec_books.iterrows():
            st.markdown(f"""
            <div class='book-card'>
                <a href="{b['goodreads_link']}" target="_blank">
                    <img src="{b['cover_url']}" width="180">
                </a>
                <div class='book-title'>{b['title']}</div>
                <div class='book-desc'>{b['description'][:100]}...</div>
            </div>
            """, unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)

        genre_feedback = st.radio(f"Do you like this genre '{user_query}'?", ("like", "dislike"))
        if st.button("Submit Feedback"):
            update_profile(name, user_query, genre_feedback)
            st.success(f"Your preference for '{user_query}' has been updated!")