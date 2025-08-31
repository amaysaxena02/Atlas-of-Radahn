from diffusers import StableDiffusionPipeline
import torch
from config import SD_MODEL_PATH, IMAGE_WIDTH, IMAGE_HEIGHT, NUM_INFERENCE_STEPS, GUIDANCE_SCALE, DEFAULT_PROMPT

import os

print("Loading Stable Diffusion model (CPU-only)...")
pipe = StableDiffusionPipeline.from_pretrained(
    SD_MODEL_PATH,
    torch_dtype=torch.float32
)
pipe = pipe.to("cpu")  # CPU only
pipe.safety_checker = None  # Disable safety checker for speed
print("Model loaded!")

def generate_map(prompt: str, output_path: str):
    """
    Generates a fantasy map using Stable Diffusion and saves it to output_path.
    """
    if not prompt:
        prompt = DEFAULT_PROMPT

    # Generate image
    image = pipe(
        prompt,
        height=IMAGE_HEIGHT,
        width=IMAGE_WIDTH,
        num_inference_steps=NUM_INFERENCE_STEPS,
        guidance_scale=GUIDANCE_SCALE
    ).images[0]

    image.save(output_path)
    print(f"Map saved to {output_path}")
