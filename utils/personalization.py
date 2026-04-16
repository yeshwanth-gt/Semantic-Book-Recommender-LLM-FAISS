user_profiles = {}

def update_profile(name, genre, feedback):
    if name not in user_profiles:
        user_profiles[name] = {"liked_genres": [], "disliked_genres": []}

    if feedback == "like" and genre not in user_profiles[name]["liked_genres"]:
        user_profiles[name]["liked_genres"].append(genre)
    elif feedback == "dislike" and genre not in user_profiles[name]["disliked_genres"]:
        user_profiles[name]["disliked_genres"].append(genre)

def get_preferred_genres(name):
    return user_profiles.get(name, {}).get("liked_genres", [])