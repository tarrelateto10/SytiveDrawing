import os
import sys
from moviepy.editor import VideoFileClip, concatenate_videoclips

input_folder = sys.argv[1]
output_video = sys.argv[2] if len(sys.argv) > 2 else "output.mp4"

video_exts = (".mp4", ".mov", ".avi", ".mkv")

# Load videos sorted by filename
video_files = sorted([
    os.path.join(input_folder, f)
    for f in os.listdir(input_folder)
    if f.lower().endswith(video_exts)
])

if not video_files:
    raise Exception("No video files found")

clips = []

# Use first video resolution as target
first_clip = VideoFileClip(video_files[0])
target_size = first_clip.size
clips.append(first_clip)

for path in video_files[1:]:
    clip = VideoFileClip(path)

    # Resize to match first clip
    if clip.size != target_size:
        clip = clip.resize(newsize=target_size)

    clips.append(clip)

# Concatenate all clips
final_clip = concatenate_videoclips(clips, method="compose")

# Export
final_clip.write_videofile(
    output_video,
    codec="libx264",
    audio_codec="aac",
    fps=30
)

# Close clips (important)
final_clip.close()
for c in clips:
    c.close()

print("✅ Finished:", output_video)
