import streamlit as st

# Initialize session_state so 'age' can be shared across pages
if "age" not in st.session_state:
    st.session_state.age = 25


def home():
    st.title("hello world")
    st.header("This is a header")
    st.subheader("This is a subheader")
    st.write("This is a text")
    st.markdown("This is a **markdown** text")

    st.header("3. text input")
    name = st.text_input("What is your name?")
    color = st.selectbox("Pick A Color", ["red", "green", "blue"])
    agree = st.checkbox("Check me out")

    if st.button("Submit"):
        st.success(
            f"Hi {name}, your favorite color is {color} and you are {st.session_state.age} years old."
        )
        st.write("Agree:", agree)

    st.header("4. Layout")
    left, right = st.columns(2)
    left.write("left column")
    rate = left.slider(
        "seberapa keren aku", min_value=0, max_value=100, value=50, step=1
    )

    right.write("right column")
    right.write(f"Skor keren: {rate}")


def slidepage():
    st.header("2. slider")
    # Save the slider value directly to session_state
    st.session_state.age = st.slider(
        "How old are you?",
        min_value=0,
        max_value=130,
        value=st.session_state.age,
        step=1,
    )
    st.write("your age", st.session_state.age, "years old")


# Sidebar (runs on all pages)
st.sidebar.header("Sidebar")
st.sidebar.write("This is a sidebar")

# Navigation (use capital 'P' in st.Page)
home_page = st.Page(home, title="Home", icon="🏠", default=True)
slider_page = st.Page(slidepage, title="Slider", icon="🎚️")

page = st.navigation([home_page, slider_page], position="hidden")
st.sidebar.page_link(home_page)
st.sidebar.page_link(slider_page)

page.run()