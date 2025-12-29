import os
import subprocess

def process_audio_stems(input_video_dir, output_audio_dir):
    """
    1. Extracts audio from .mp4
    2. Isolates Vocals (removes background laughter) using Demucs
    """
    os.makedirs(output_audio_dir, exist_ok=True)
    temp_dir = "temp_audio"
    os.makedirs(temp_dir, exist_ok=True)

    for vid_file in os.listdir(input_video_dir):
        if vid_file.endswith(".mp4"):
            video_path = os.path.join(input_video_dir, vid_file)
            file_id = vid_file.replace(".mp4", "")
            temp_wav = f"{temp_dir}/{file_id}.wav"

            # Step 1: Extract raw wav (16kHz, Mono for Wav2Vec)
            subprocess.run([
                "ffmpeg", "-i", video_path, "-ac", "1", "-ar", "16000", 
                temp_wav, "-y"
            ], check=True, capture_output=True)

            # Step 2: Run Demucs to isolate vocals
            # This creates a folder: separated/htdemucs/{file_id}/vocals.wav
            print(f"Isolating vocals for: {file_id}")
            subprocess.run([
                "demucs", "--two-stems", "vocals", "-o", "separated", temp_wav
            ], check=True)

            # Step 3: Move the clean vocals to your final processed folder
            clean_vocal_path = f"separated/htdemucs/{file_id}/vocals.wav"
            final_path = os.path.join(output_audio_dir, f"{file_id}.wav")
            os.rename(clean_vocal_path, final_path)

# Usage
process_audio_stems("data/utterances", "processed/audio_clean")