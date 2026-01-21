import os
import cv2
import numpy as np
import shutil
import time
import json

FRAME_DIR = "frames"
taskFolder = 'task'
resultFolder = "result"

def create_image(task_image_path,img_path):
    filename_only, file_extension = os.path.splitext(img_path)
    img = cv2.imread(task_image_path)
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
    os.makedirs(f"{resultFolder}/{filename_only}", exist_ok=True)
    cv2.imwrite(f"{resultFolder}/{filename_only}/{filename_only}.{file_extension}", cv2.cvtColor(result, cv2.COLOR_RGB2BGR))
    
    print("Done in", time.time() - start_time, "sec")
    os.remove(resume_file)
    os.remove(result_file)
    
def merge_images(img_path):
    filename_only, ext = os.path.splitext(img_path)
    frames = sorted(os.listdir(FRAME_DIR))

    os.makedirs(f"{resultFolder}/{filename_only}", exist_ok=True)
    print(f"Merging frames into {filename_only} video...")

    start_time = time.time()

    # ขนาดภาพ
    h, w, _ = cv2.imread(f"{FRAME_DIR}/{frames[0]}").shape

    total_frames = len(frames)

    # FPS สูงสุดเท่าที่ codec รองรับ (ปลอดภัย)
    fps = min(total_frames, 120)

    print(f"Using FPS = {fps}")

    fourcc = cv2.VideoWriter_fourcc(*"mp4v")
    video = cv2.VideoWriter(
        f"{resultFolder}/{filename_only}/{filename_only}.mp4",
        fourcc,
        fps,
        (w, h)
    )

    for f in frames:
        frame = cv2.imread(f"{FRAME_DIR}/{f}")
        video.write(frame)

    video.release()
    # shutil.move(img_path, f"{resultFolder}/{filename_only}/{filename_only}.{ext}")

    shutil.rmtree(FRAME_DIR)

    print("Done in", time.time() - start_time, "sec")




def main():

    for file in sorted(os.listdir(taskFolder)):
        if file.endswith('.jpeg'):
            os.makedirs(FRAME_DIR, exist_ok=True)
            task_image_full_path = os.path.join(taskFolder, file)

            create_image(task_image_full_path,file)
            merge_images(file)

            # os.remove(resume_file)
            # os.remove(result_file)
            # os.remove(FRAME_DIR)

            os.remove(f"{taskFolder}/{file}")


if __name__ == "__main__":
    main()