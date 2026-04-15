import streamlit as st
from api_calling import note_genarator, audio_transcription,quiz_genarator
from PIL import Image
st.title("Note Summary and Quiz Genarator")
st.markdown("upload upto 3 images to genarate Note Summary and Quizes")
st.divider()
with st.sidebar:
    st.header("Controls")
    images = st.file_uploader(
        "Upload your photos",type=["Jpg","jpeg","png"],accept_multiple_files=True

    )
    

    pil_images =[]

    for img in images:
        pil_img = Image.open(img)
        pil_images.append(pil_img)
    
    if images:
        if len(images)>3:
            st.error("please upload only 3 images")
        else:
            col = st.columns(len(images)) # how many image 
            st.subheader("Uploaded images")
            for i,img in enumerate(images):
                with col[i]:
                    st.image(images)

      # difficulty              
    selected_options = st.selectbox("Enter the difficulty Options",("Easy","Medium","Hard"),index=None)
    

    pressed = st.button("Click the button to initiate AI",type="primary")

if pressed:
    if not images:
        st.error("You must uploded 1 images")
    if not selected_options:
        st.error("You must selected difficulty")

    if images and selected_options:
        # Note
        with st.container(border=True):
            st.subheader("Your Note")
            # the portion below api call
            with st.spinner("Ai is writing notes for you"):
                generated_notes = note_genarator(pil_images)
                st.markdown(generated_notes)

            


        # Audio transcript
        with st.container(border=True):
            st.subheader("Your Audio Transcript")
            # the portion below api call
            with st.spinner("Genarated the audio above the message"):

             audio_transcipt =  audio_transcription(generated_notes)
             st.audio(audio_transcipt)


        #Quiz
        with st.container(border=True):
            st.subheader(f"Quiz ({selected_options})difficulty")
            # the portion below api call
            with st.spinner("AI is generating the quizzes"):
                 quizzes = quiz_genarator(pil_images,selected_options)
                 st.markdown(quizzes)
        


           

