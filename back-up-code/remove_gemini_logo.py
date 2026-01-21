import torch
from diffusers import StableDiffusionInpaintPipeline
from PIL import Image

# โหลดภาพ
image = Image.open("Gemini_Generated_Image_6719q16719q16719.png").convert("RGB")
mask  = Image.open("mask.png").convert("L")  # ขาว = ลบโลโก้

pipe = StableDiffusionInpaintPipeline.from_pretrained(
    "runwayml/stable-diffusion-inpainting",
    torch_dtype=torch.float16
).to("cuda")

prompt = """
soft pastel illustration, clean kitchen background,
flat cute illustration style, smooth color, consistent line art
"""

result = pipe(
    prompt=prompt,
    image=image,
    mask_image=mask,
    strength=0.95,
    guidance_scale=7.5
).images[0]

result.save("output_inpaint_ai.png")
