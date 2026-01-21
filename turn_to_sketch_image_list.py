import cv2
import os
import torch
from diffusers import AutoPipelineForInpainting
from PIL import Image
import sys

TASK_FOLDER = sys.argv[1] if len(sys.argv) > 1 else 'books/book 2'

demoFolder = TASK_FOLDER + '/coloring'
resultFolder = TASK_FOLDER + '/sketch images'

def sketch_image(image_path):
    # 1. Read the image
    image = cv2.imread(image_path) 

    # 2. Convert to Grayscale
    gray_image = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    # 3. Invert the grayscale image
    inverted_image = 255 - gray_image

    # 4. Blur the inverted image (Gaussian Blur)
    # The kernel size (e.g., (111, 111)) controls the level of blur/detail in the sketch.
    blurred_image = cv2.GaussianBlur(inverted_image, (111, 111), 0)

    # 5. Create the sketch by blending (dividing) the grayscale image with the inverted-blurred image
    inverted_blurred = 255 - blurred_image
    sketch_image = cv2.divide(gray_image, inverted_blurred, scale=256.0)

    return sketch_image

def remove_gemini_logo(image_path):
    image = Image.open(image_path).convert("RGB")
    mask  = Image.open("gemini_mask.png").convert("L")

    pipe = AutoPipelineForInpainting.from_pretrained("diffusers/stable-diffusion-xl-1.0-inpainting-0.1", torch_dtype=torch.float32, variant="fp16")

    # ปรับจูน CPU
    pipe = pipe.to("cpu")
    pipe.safety_checker = None
    pipe.enable_attention_slicing()

    prompt = """
    no text no logo
    """

    result = pipe(
        prompt=prompt,
        image=image,
        mask_image=mask,
        guidance_scale=8.0,
        num_inference_steps=20,  # steps between 15 and 30 work well for us
        strength=0.99,  # make sure to use `strength` below 1.0
        ).images[0]

    return result




def main():

    for file in os.listdir(demoFolder):
        if file.endswith('.png') or file.endswith('.jpg') or file.endswith('.jpeg'):
            task_image_full_path = os.path.join(demoFolder, file)
            os.makedirs(resultFolder, exist_ok=True)
            result_path = os.path.join(resultFolder, f'sketch_{file}')

            # ถ้ามีไฟล์ sketch อยู่แล้ว → ข้าม
            if os.path.exists(result_path):
                print(f"Skip existing sketch: {result_path}")
                continue

            # remove gemini logo
            remove_gemini_logo_result = remove_gemini_logo(task_image_full_path)
            remove_gemini_logo_result.save(result_path)

            # Save the sketch image
            sketch_image_result = sketch_image(result_path)
            cv2.imwrite(result_path, sketch_image_result)
            print(f"Processed and saved: {result_path}")
main()