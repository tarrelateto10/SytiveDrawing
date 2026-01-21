import cv2
import numpy as np
import time
import os

# --- Configuration ---
INPUT_IMAGE = "task/Gemini_Generated_Image_1nub9x1nub9x1nub.jpeg"
OUTPUT_VIDEO = "painting_process.mp4"
PIXELS_PER_FRAME = 1000  # Higher = Faster render, Shorter video. Lower = Slower, Longer video.
FPS = 30                 # Frames per second for the video

def create_painting_animation():
    if not os.path.exists(INPUT_IMAGE):
        print(f"Error: {INPUT_IMAGE} not found.")
        return

    # 1. Load and Prep Image
    print("Loading and processing image...")
    img = cv2.imread(INPUT_IMAGE)
    h, w, _ = img.shape
    
    # Flatten pixels to (N, 3)
    pixels = img.reshape(-1, 3)
    
    # 2. Vectorized Sorting (The Speedup)
    # np.unique returns unique colors and 'inverse' indices which map pixels to those colors
    # We essentially want to draw pixels belonging to color 0, then color 1, etc.
    # We argsort the 'inverse' array to get the order of pixel indices sorted by color.
    start_sort = time.time()
    _, inverse = np.unique(pixels, axis=0, return_inverse=True)
    sorted_pixel_indices = np.argsort(inverse)
    print(f"Data sorted in {time.time() - start_sort:.4f} sec")

    # 3. Initialize Video Writer (The Space Saver)
    # Using mp4v codec for good compression
    fourcc = cv2.VideoWriter_fourcc(*'mp4v')
    out = cv2.VideoWriter(OUTPUT_VIDEO, fourcc, FPS, (w, h))

    # Initialize blank white canvas
    canvas = np.ones((h, w, 3), dtype=np.uint8) * 255
    # (Optional) If you want the canvas to start black:
    # canvas = np.zeros((h, w, 3), dtype=np.uint8)

    print(f"Total pixels to draw: {len(sorted_pixel_indices)}")
    print("Rendering video...")
    
    start_render = time.time()
    
    # 4. Batch Drawing Loop
    total_pixels = len(sorted_pixel_indices)
    
    # Iterate through the sorted indices in chunks
    for i in range(0, total_pixels, PIXELS_PER_FRAME):
        # Get the current batch of pixel indices (flat indices)
        batch_indices = sorted_pixel_indices[i : i + PIXELS_PER_FRAME]
        
        # Convert flat indices back to (row, col) coordinates
        # using unravel_index is faster than manual math
        rows, cols = np.unravel_index(batch_indices, (h, w))
        
        # Update the canvas efficiently using NumPy indexing
        # We grab the colors from the original flattened pixel array
        canvas[rows, cols] = pixels[batch_indices]
        
        # Write the frame to video
        out.write(canvas)
        
        # Progress indicator every 10%
        if i % (total_pixels // 10) < PIXELS_PER_FRAME:
            percent = (i / total_pixels) * 100
            print(f"Progress: {percent:.1f}%")

    # Ensure the final completed image is written
    out.write(canvas)
    
    # Release resources
    out.release()
    print(f"Done! Video saved to {OUTPUT_VIDEO}")
    print(f"Total rendering time: {time.time() - start_render:.2f} sec")

if __name__ == "__main__":
    create_painting_animation()