import cv2
import numpy as np
import json
import os
import time

FRAME_DIR = "frames"
os.makedirs(FRAME_DIR, exist_ok=True)

# โหลดภาพ
img = cv2.imread("IMG_6093_1080.jpg")
img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
h, w, _ = img.shape

# --- เตรียมตำแหน่งของแต่ละสี ---
pixels = img.reshape(-1, 3)
unique_colors, inverse = np.unique(pixels, axis=0, return_inverse=True)

color_positions = {tuple(c): [] for c in unique_colors}

for idx, color_id in enumerate(inverse):
    y = idx // w
    x = idx % w
    color_positions[tuple(unique_colors[color_id])].append((y, x))

# เรียงสี
unique_colors = sorted([tuple(c) for c in unique_colors])

# โหลด progress
resume_file = "resume.json"
if os.path.exists(resume_file):
    with open(resume_file, "r") as f:
        state = json.load(f)
    start_color_index = state["color_index"]
    start_pos_index = state["pos_index"]
    frame_count = state["frame"]
else:
    start_color_index = 0
    start_pos_index = 0
    frame_count = 0

# โหลดผลลัพธ์
result_file = "progress.png"
if os.path.exists(result_file):
    result = cv2.cvtColor(cv2.imread(result_file), cv2.COLOR_BGR2RGB)
else:
    result = np.ones((h, w, 3), dtype=np.uint8) * 255

start_time = time.time()
print("Total unique colors:", len(unique_colors))

# --- เริ่มวาด ---
for c_idx in range(start_color_index, len(unique_colors)):
    color = unique_colors[c_idx]
    pos_list = color_positions[color]

    for p_idx in range(start_pos_index, len(pos_list)):
        y, x = pos_list[p_idx]
        result[y, x] = color

        # save frame
        frame_path = f"{FRAME_DIR}/{frame_count:08d}.jpg"
        cv2.imwrite(frame_path, cv2.cvtColor(result, cv2.COLOR_RGB2BGR))
        frame_count += 1

        # save progress ทุก 3000 คำสั่งวาด
        if frame_count % 3000 == 0:
            cv2.imwrite(result_file, cv2.cvtColor(result, cv2.COLOR_RGB2BGR))
            with open(resume_file, "w") as f:
                json.dump({
                    "color_index": c_idx,
                    "pos_index": p_idx,
                    "frame": frame_count
                }, f)

    # reset pos index เมื่อเปลี่ยนสีใหม่
    start_pos_index = 0

# save final
cv2.imwrite(result_file, cv2.cvtColor(result, cv2.COLOR_RGB2BGR))
print("Done in", time.time() - start_time, "sec")
os.remove(resume_file)
