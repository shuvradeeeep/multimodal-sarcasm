import os
import subprocess
import cv2

def fast_slice_video(video_input_dir, output_base_dir, num_chunks=30):
    """
    Uses FFmpeg to extract frames in a single pass. 
    Much faster than OpenCV for large batches.
    """
    os.makedirs(output_base_dir, exist_ok=True)
    video_files = [f for f in os.listdir(video_input_dir) if f.endswith('.mp4')]
    
    for vid in video_files:
        file_id = vid.split('.')[0]
        video_path = os.path.join(video_input_dir, vid)
        chunk_dir = os.path.join(output_base_dir, file_id)
        os.makedirs(chunk_dir, exist_ok=True)

        # 1. Get duration of the video using OpenCV (quick)
        cap = cv2.VideoCapture(video_path)
        fps = cap.get(cv2.CAP_PROP_FPS)
        total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
        duration = total_frames / fps
        cap.release()

        # 2. Calculate the required frame rate to get exactly num_chunks
        # e.g., if duration is 5s, we need 6 frames per second to get 30 frames.
        extract_fps = num_chunks / duration

        # 3. FFmpeg Command:
        # -i: input
        # -vf: video filter (fps sets the rate, scale resizes it to 224 for CLIP immediately)
        # %02d: naming convention
        FFMPEG="C:\\ffmpeg\\bin\\ffmpeg.exe"
        cmd = [
            FFMPEG, '-i', video_path, 
            '-vf', f'fps={extract_fps},scale=224:224', 
            f'{chunk_dir}/chunk_%02d.jpg', 
            '-loglevel', 'quiet', '-y'
        ]
        
        subprocess.run(cmd)
        print(f"  [✓] Fast Processed: {file_id}")

# Run the fast version
fast_slice_video("data/utterances_final", "processed/frame", num_chunks=30)