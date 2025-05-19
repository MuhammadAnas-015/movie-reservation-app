import streamlit as st
from datetime import datetime

# ----------------------- Classes ----------------------- #
class User:
    def __init__(self, username, password):
        self.username = username
        self.password = password

    def check_login(self, username, password):
        return self.username == username and self.password == password

class Movie:
    def __init__(self, title, time, seats, poster_url):
        self.title = title
        self.time = time
        self.seats = seats
        self.poster_url = poster_url

    def reserve_seat(self):
        if self.seats > 0:
            self.seats -= 1
            return True
        return False

# --------------------- Sample Data --------------------- #
user = User("anas", "1234")

movies = [
    Movie("Avengers: Endgame", "6:00 PM", 10, "https://m.media-amazon.com/images/I/81ExhpBEbHL._AC_SY679_.jpg"),
    Movie("Inception", "8:00 PM", 5, "https://m.media-amazon.com/images/I/51zUbui+gbL._AC_.jpg"),
    Movie("Interstellar", "10:00 PM", 8, "https://m.media-amazon.com/images/I/71n58YhjMPL._AC_SY679_.jpg")
]

# -------------------- Streamlit App -------------------- #
st.set_page_config(page_title="Movie Booking", layout="centered")

if 'logged_in' not in st.session_state:
    st.session_state.logged_in = False

st.title("Movie Ticket Reservation System")

if not st.session_state.logged_in:
    st.subheader("Login")
    username = st.text_input("Username")
    password = st.text_input("Password", type="password")
    if st.button("Login"):
        if user.check_login(username, password):
            st.session_state.logged_in = True
            st.success("Login successful!")
        else:
            st.error("Invalid username or password")
else:
    st.subheader("Available Movies")
    for idx, m in enumerate(movies):
        with st.container():
            cols = st.columns([1, 2])
            with cols[0]:
                st.image(m.poster_url, width=150)
            with cols[1]:
                st.markdown(f"**{m.title}**")
                st.write(f"Time: {m.time}")
                st.write(f"Seats Available: {m.seats}")
                if st.button(f"Reserve Seat for {m.title}", key=idx):
                    if m.reserve_seat():
                        st.success(f"Seat reserved for {m.title} at {m.time}!")
                    else:
                        st.warning("Sorry, no seats available for this movie.")

    if st.button("Logout"):
        st.session_state.logged_in = False
        st.experimental_rerun()


