import os, sys
import ffmpeg

def assemble_film(scenes_dir, output_path):
    video_clips = []
    
    for i in range(10):  # Max 10 scenes
        mp4_path = f"{scenes_dir}/scene_{i}.mp4"
        mp3_path = f"{scenes_dir}/scene_{i}.mp3"
        
        if os.path.exists(mp4_path):
            video = ffmpeg.input(mp4_path)
            
            if os.path.exists(mp3_path):
                audio = ffmpeg.input(mp3_path)
                video = ffmpeg.concat(video, audio, v=1, a=1)
            
            video_clips.append(video)
    
    if video_clips:
        final = ffmpeg.concat(*video_clips, v=1, a=1)
        ffmpeg.output(final, output_path, vcodec='libx264', acodec='aac').run()

if __name__ == "__main__":
    assemble_film(sys.argv[1], sys.argv[2])