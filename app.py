import streamlit as st
import pandas as pd
import numpy as np

# Title Section
st.title("My First Streamlit App")
st.write("Hello Nandini")
st.text("Let's start")

# Text Input + Button
name = st.text_input("Enter name")
if st.button("Greet"):
    st.success(f"Hello, {name}!")

# Sample DataFrame
df = pd.DataFrame(
    np.random.randn(10, 2),
    columns=["A", "B"]
)

st.line_chart(df)
st.bar_chart(df)

# Sidebar
st.sidebar.title("Navigation")

# Image (Make sure image.jpeg exists in same folder)
st.image("image.jpg", caption="Sample Image")

# Video
st.video("https://www.youtube.com/watch?v=9QXCkMTbrSk&t=786s")

# Headers
st.header("This is header")
st.subheader("This is subheader")

# Markdown
st.markdown("*Italic*  \n**Bold**  \n`Code`  \n[Link](https://streamlit.io)")

# Code Block
st.code("for i in range(5):\n    print(i)", language="python")

# More Inputs
st.text_input("What's your name?")
st.text_area("What's your message?")
st.number_input("Enter a number", min_value=0, max_value=100)

# Slider (Fixed — slider does not take string options)
st.slider("Choose a number", min_value=0, max_value=10)

# Selectbox
st.selectbox("Choose a color", options=["Red", "Green", "Blue"])

# Multiselect
st.multiselect("Choose your hobbies", options=["Reading", "Sports", "Music"])

# Radio Button (Fixed Option B)
st.radio("Pick one", ["Option A", "Option B"])

# Checkbox Section (Fixed Indentation)
if st.checkbox("Show Details"):
    st.info("Here are the details...")
    
    option = st.radio(
        "Choose an option",
        ["Option 1", "Option 2", "Option 3"]
    )
    
    if option == "Option 1":
        st.write("You selected Option 1")
    elif option == "Option 2":
        st.write("You selected Option 2")
    else:
        st.write("You selected Option 3")