import streamlit as st
import os
import time
import sys

# ✅ Fix import path FIRST
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from main import process_audio

st.title("WAV to Text Converter")

# Upload file
uploaded_file = st.file_uploader("Choose a WAV file", type=["wav"])

if uploaded_file is not None:
    # Play audio
    st.audio(uploaded_file, format="audio/wav")

    # Create temp folder
    os.makedirs("temp", exist_ok=True)

    # Save file
    file_path = os.path.join("temp", f"{int(time.time())}_{uploaded_file.name}")

    with open(file_path, "wb") as f:
        f.write(uploaded_file.getbuffer())

    st.success("File uploaded successfully!")

    # Transcribe button
    if st.button("Transcribe"):
        with st.spinner("Processing audio... please wait ⏳"):
            result = process_audio(file_path)

        # Show result
        st.subheader("Transcription Output")
        st.text_area("Result", result, height=300)

        # Download option
        st.download_button(
            label="Download Text",
            data=result,
            file_name="transcription.txt",
            mime="text/plain"
        )