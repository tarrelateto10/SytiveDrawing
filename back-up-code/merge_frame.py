import cv2
import os

FRAME_DIR = "frames"
frames = sorted(os.listdir(FRAME_DIR))

h, w, _ = cv2.imread(f"{FRAME_DIR}/{frames[0]}").shape

fps = 60
fourcc = cv2.VideoWriter_fourcc(*"mp4v")
video = cv2.VideoWriter("final_timelapse_skip.mp4", fourcc, fps, (w, h))

for i,f in enumerate(frames):
    if (i + 1) % 100 == 0:  
        continue
    frame = cv2.imread(f"{FRAME_DIR}/{f}")
    video.write(frame)

video.release()
print("Final video generated!")
