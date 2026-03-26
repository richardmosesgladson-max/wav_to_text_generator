import requests

def improve_text(text):
    """
    Uses local Ollama (TinyLlama) to clean and summarize text
    """

    prompt = f"""
Clean and summarize the following transcription.
Fix grammar, punctuation, and clarity.

Text:
{text}
"""

    response = requests.post(
        "http://localhost:11434/api/generate",
        json={
            "model": "tinyllama",
            "prompt": prompt,
            "stream": False
        }
    )

    if response.status_code != 200:
        raise Exception(f"Ollama Error: {response.text}")

    result = response.json()

    return result["response"]


# 🧪 Test
if __name__ == "__main__":
    sample_text = "hello this is a test audio transcription with errors and no punctuation"
    output = improve_text(sample_text)
    print("\nImproved Text:\n")
    print(output)