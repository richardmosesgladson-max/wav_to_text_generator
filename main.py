from src.chunking import split_audio
from src.transcribe import transcribe_audio
from src.llm import improve_text
import os

def process_audio(file_path):
    # Step 1: Split audio into chunks
    chunks = split_audio(file_path)

    full_text = ""

    # Step 2: Transcribe each chunk
    for chunk in chunks:
        text = transcribe_audio(chunk)
        full_text += text + " "

    # Step 3: Improve text using LLM
    final_text = improve_text(full_text)

    # Step 4: Cleanup chunk files (optional but recommended)
    for chunk in chunks:
        if os.path.exists(chunk):
            os.remove(chunk)

    return final_text


# 🧪 Test this file directly
if __name__ == "__main__":
    output = process_audio("test.wav")
    print("\nFinal Output:\n")
    print(output)