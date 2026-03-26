import os
import subprocess

def split_audio(file_path, chunk_duration=30):
    """
    Split audio using ffmpeg (no pydub)
    chunk_duration in seconds
    """

    os.makedirs("chunks", exist_ok=True)

    base_name = os.path.basename(file_path).split(".")[0]
    output_pattern = f"chunks/{base_name}_chunk_%03d.wav"

    command = [
        "ffmpeg",
        "-i", file_path,
        "-f", "segment",
        "-segment_time", str(chunk_duration),
        "-c", "copy",
        output_pattern
    ]

    subprocess.run(command, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

    # Collect chunk files
    chunk_files = sorted([
        os.path.join("chunks", f)
        for f in os.listdir("chunks")
        if f.startswith(base_name)
    ])

    return chunk_files