Welcome to the project of hiding and revealing text in photos.

1. This project is written in two files.
1.1 In the hide_reveal_project.py file and in the hide_text() function, we provide an image along with the text we want to hide.
The third item we provide to this function is the file name, which we can give any name we want so that it is saved with the same name.
1.2 In the reveal_text() function, we give it the path of the file to extract the text contained in the file.
If there is no text in the image, it displays the phrase "Not Text".
1.3 Don't forget that the images are uploaded to the images folder in the project path after the text is hidden.

2. In the hide_reveal_streamlit.py file, we have written a user interface with Streamlit so that we can make it easier for users to access features in this environment.
2.2 If the user selects the "Hide Text in Image" option, they can hide the text by uploading an image, then writing the text they want to hide, and also entering a desired name for saving the image.
Please note that the uploaded image format must be either png or jpg.
2.3 If the user selects the "Reveal Text in Image" option, they can upload the photo to see if there is any hidden text in the photo, otherwise it will display the phrase "Not Text".