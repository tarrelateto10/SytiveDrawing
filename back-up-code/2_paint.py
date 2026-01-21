import torch
from diffusers import AutoPipelineForInpainting
from PIL import Image

# โหลดภาพ
image = Image.open("Gemini_Generated_Image_9sc5v19sc5v19sc5.png").convert("RGB")
mask  = Image.open("gemini_mask.png").convert("L")
# runwayml/stable-diffusion-inpainting
pipe = AutoPipelineForInpainting.from_pretrained("diffusers/stable-diffusion-xl-1.0-inpainting-0.1", torch_dtype=torch.float32, variant="fp16")
orig_size = image.size  # (width, height)

pipe = pipe.to("cpu")

# ปรับจูน CPU
pipe.safety_checker = None
pipe.enable_attention_slicing()

prompt = """
minimal flat pastel illustration
soft warm color palette
clean background
consistent thin line art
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

# result = result.resize(orig_size, Image.LANCZOS)


result.save("output_gemini_removed_cpu.png")
