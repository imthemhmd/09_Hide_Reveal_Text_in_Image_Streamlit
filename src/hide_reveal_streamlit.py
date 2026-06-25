import streamlit as st
from PIL import Image
import hide_reveal_project

st.set_page_config("Stegano Project", layout="wide")
st.title("Welcom To My Project Stegano")

option = st.sidebar.selectbox("Options", ("Hide Text in Image", "Reveal Text in Image"), index=None)

if option == "Hide Text in Image":
    upload_image = st.file_uploader("Browes Your Image", 
                                    type=['png', 'jpg'])
    text_image = st.text_area("Enter Your Text:")

    if upload_image and text_image:
        path_image = Image.open(upload_image)
        name_file = st.text_input("Enter Your Name File:")
        if st.button("Save Final Image:"):
            hide_reveal_project.hide_text(path_image, text_image, name_file)
            st.success("New Secret Image Created")


        
elif option == "Reveal Text in Image":
    upload_image = st.file_uploader("Select Your Final Image", 
                                    type=['png'])
    if upload_image:
        path_image = Image.open(upload_image)
        if st.button("Reveal Message"):
            message = hide_reveal_project.reveal_text(path_image)
            if message != "Not Text":
                st.text_area("Text Out Put", message)
            elif message == "Not Text":
                st.error("Not Text")
