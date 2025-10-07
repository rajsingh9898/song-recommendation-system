import streamlit as st
import random as rand

st.set_page_config(layout="wide", page_title="Random Song Selector", page_icon="🎵")


# Helper function to create clickable thumbnails
def get_thumbnail_html(youtube_url):
    video_id = youtube_url.split("v=")[-1]
    thumbnail_url = f"https://img.youtube.com/vi/{video_id}/hqdefault.jpg"
    return f'<a href="{youtube_url}" target="_blank"><img src="{thumbnail_url}" style="width:100%; height:auto; border-radius:10px;"></a>'


# Moods and their songs with YouTube links
def happy():
    songs = [
        ("Happy", "https://www.youtube.com/watch?v=y6Sxv-sUYtM"),
        ("Can't Stop the Feeling!", "https://www.youtube.com/watch?v=ru0K8uYEZWw"),
        ("Uptown Funk", "https://www.youtube.com/watch?v=OPf0YbXqDm0"),
        ("Dance Monkey", "https://www.youtube.com/watch?v=q0hyYWKXF0Q"),
        ("Shape of You", "https://www.youtube.com/watch?v=JGwWNGJdvx8"),
    ]
    return rand.choice(songs)


def sad():
    songs = [
        ("Someone Like You", "https://www.youtube.com/watch?v=hLQl3WQQoQ0"),
        ("Channa Mereya", "https://www.youtube.com/watch?v=284Ov7ysmfA"),
        ("Fix You", "https://www.youtube.com/watch?v=k4V3Mo61fJM"),
        ("Teri Galiyan", "https://www.youtube.com/watch?v=Ik-0bsCR9zo"),
        ("Kabira", "https://www.youtube.com/watch?v=jHNNMj5bNQw"),
    ]
    return rand.choice(songs)


def broken():
    songs = [
        ("Tujhe Bhula Diya", "https://www.youtube.com/watch?v=gf5fPjuMpD4"),
        ("Hurt", "https://www.youtube.com/watch?v=8AHCfZTRGiI"),
        ("Someone Like You", "https://www.youtube.com/watch?v=hLQl3WQQoQ0"),
        ("Channa Mereya", "https://www.youtube.com/watch?v=284Ov7ysmfA"),
        ("Talking To The Moon", "https://www.youtube.com/watch?v=RQUuqbzQVsY"),
    ]
    return rand.choice(songs)


def romantic():
    songs = [
        ("Perfect", "https://www.youtube.com/watch?v=2Vv-BfVoq4g"),
        ("Tum Hi Ho", "https://www.youtube.com/watch?v=Umqb9KENgmk"),
        ("Can't Help Falling in Love", "https://www.youtube.com/watch?v=vGJTaP6anOU"),
        ("Enna Sona", "https://www.youtube.com/watch?v=SWmQbk5h86w"),
        ("Thinking Out Loud", "https://www.youtube.com/watch?v=lp-EO5I60KA"),
        ("saiyaara","https://www.youtube.com/watch?v=BSJa1UytM8w&list=RDBSJa1UytM8w&start_radio=1"),
    ]
    return rand.choice(songs)


def energetic():
    songs = [
        ("Don't Stop Believin'", "https://www.youtube.com/watch?v=1k8craCGpgs"),
        ("Jai Ho", "https://www.youtube.com/watch?v=AI8zIE3tQfA"),
        ("Eye of the Tiger", "https://www.youtube.com/watch?v=btPJPFnesV4"),
        ("Can't Hold Us", "https://www.youtube.com/watch?v=2zNSgSzhBfM"),
        ("Happy", "https://www.youtube.com/watch?v=y6Sxv-sUYtM"),
    ]
    return rand.choice(songs)


# Sidebar and song selection
st.sidebar.title('Random Song Selector')
option = st.sidebar.selectbox(
    'Mood Song Randomizer',
    ('Happy', 'Sad', 'Broken', 'Romantic', 'Energetic'),
    index=0,
    placeholder="Select your Mood"
)

st.sidebar.write('You selected:', option)

# Song selection and display
if option == "Happy":
    song_name, song_link = happy()
elif option == "Sad":
    song_name, song_link = sad()
elif option == "Broken":
    song_name, song_link = broken()
elif option == "Romantic":
    song_name, song_link = romantic()
else:  # Energetic
    song_name, song_link = energetic()

# Display selected song
st.write(f"### {song_name}")
thumbnail_html = get_thumbnail_html(song_link)
st.markdown(thumbnail_html, unsafe_allow_html=True)
