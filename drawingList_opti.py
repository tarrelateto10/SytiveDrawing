import os
import cv2
import numpy as np
import time
import sys

TASK_FOLDER = sys.argv[1] if len(sys.argv) > 1 else 'books/book 1/'
# --- Configuration ---
TASK_FOLDER = sys.argv[1] + '/colorize_rm_logo' if len(sys.argv) > 1 else 'task'
RESULT_FOLDER = sys.argv[2] + '/final_drawing' if len(sys.argv) > 2 else "result"
ALL_VIDEO_FOLDER = f"{RESULT_FOLDER}/final_drawing/all_videos"
PIXELS_PER_FRAME = 500   # How many pixels to draw per video frame (Higher = Faster Video)
FPS = 60                  # Frame rate of the output video

def process_image_to_video(file_name):
    """
    Reads an image, creates a painting animation video directly, 
    and saves the final result.
    """
    task_image_path = os.path.join(TASK_FOLDER, file_name)
    filename_only, file_extension = os.path.splitext(file_name)
    
    # 1. Setup Output Directories
    output_dir = os.path.join(RESULT_FOLDER, filename_only)
    output_all_video_dir = os.path.join(ALL_VIDEO_FOLDER)
    os.makedirs(output_dir, exist_ok=True)
    
    output_video_path = os.path.join(output_dir, f"{filename_only}.mp4")
    output_image_path = os.path.join(output_dir, f"{filename_only}{file_extension}")
    output_video_path_all = os.path.join(output_all_video_dir, f"{filename_only}.mp4")
    print(f"Processing: {file_name}")
    start_time = time.time()

    if os.path.exists(output_video_path_all):
        print(f"Skip existing sketch: {output_video_path_all}")
        return False

    # 2. Load Image
    img = cv2.imread(task_image_path)
    if img is None:
        print(f"Error reading {task_image_path}")
        return False
        
    h, w, _ = img.shape
    
    # 3. Vectorized Sorting (The Speed Optimization)
    # Instead of looping through pixels, we use NumPy to sort them all at once by color.
    pixels = img.reshape(-1, 3) # Flatten to list of pixels
    
    # Get unique colors and the inverse indices that map pixels to these colors
    # return_inverse=True gives us an array of size (h*w) with color IDs
    _, inverse = np.unique(pixels, axis=0, return_inverse=True)
    
    # Sort the indices so we process pixels grouped by color
    # This gives us the order to draw pixels: all color 0, then all color 1, etc.
    sorted_pixel_indices = np.argsort(inverse)
    
    print(f"  - Sorting pixels completed.")

    # 4. Initialize Video Writer (The Storage Optimization)
    # We write directly to MP4, skipping the 'frames' folder entirely.
    fourcc = cv2.VideoWriter_fourcc(*"mp4v")
    video = cv2.VideoWriter(output_video_path, fourcc, FPS, (w, h))
    video_all = cv2.VideoWriter(output_video_path_all, fourcc, FPS, (w, h))

    # Start with a white canvas
    canvas = np.ones((h, w, 3), dtype=np.uint8) * 255
    # or use: canvas = np.zeros((h, w, 3), dtype=np.uint8) # for black canvas

    total_pixels = len(sorted_pixel_indices)
    
    # 5. Draw and Write Video in Batches
    # We process PIXELS_PER_FRAME at a time to keep the video length reasonable
    for i in range(0, total_pixels, PIXELS_PER_FRAME):
        # Get the batch of indices to draw
        batch_indices = sorted_pixel_indices[i : i + PIXELS_PER_FRAME]
        
        # Convert flat indices back to (y, x) coordinates
        rows, cols = np.unravel_index(batch_indices, (h, w))
        
        # Draw pixels onto the canvas
        # We look up the original colors using the batch indices
        canvas[rows, cols] = pixels[batch_indices]
        
        # Write the updated canvas to the video file
        video.write(canvas)
        video_all.write(canvas)

    # Ensure the final fully painted frame is written
    video.write(canvas)
    video.release()
    video_all.write(canvas)
    video_all.release()
    
    # 6. Save the final static image
    cv2.imwrite(output_image_path, canvas)
    
    elapsed = time.time() - start_time
    print(f"  - Done in {elapsed:.2f} sec. Saved to {output_dir}")
    return True

def main():
    # Ensure folders exist
    os.makedirs(TASK_FOLDER, exist_ok=True)
    os.makedirs(RESULT_FOLDER, exist_ok=True)
    os.makedirs(ALL_VIDEO_FOLDER, exist_ok=True)

    files = sorted(os.listdir(TASK_FOLDER))
    if not files:
        print(f"No files found in '{TASK_FOLDER}'")
        return

    for file in files:
        # Check for valid image extensions
        if file.lower().endswith(('.jpg', '.jpeg', '.png', '.bmp')):
            success = process_image_to_video(file)
            
            if success:
                # Remove source file after successful processing
                # try:
                #     # os.remove(os.path.join(TASK_FOLDER, file))
                #     print(f"  - Removed source file: {file}")
                # except OSError as e:
                #     print(f"  - Error removing file: {e}")
                print(f"  - Process Success source file: {file}")
            else:
                print(f"  - Skipped removal due to processing error.")

if __name__ == "__main__":
    main()