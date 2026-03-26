import whisper
model=whisper.load_model('base')
def transcribe_audio(file_path):
    result=model.transcribe(file_path)
    text=result["text"]
    return text 
