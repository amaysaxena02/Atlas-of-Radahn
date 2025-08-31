import os
from pathlib import Path

# Base paths
BASE_DIR = Path(__file__).resolve().parent
OUTPUT_DIR = BASE_DIR / "generated_maps"
os.makedirs(OUTPUT_DIR, exist_ok=True)

# Stable Diffusion settings
SD_MODEL_PATH = "runwayml/stable-diffusion-v1-5"  # CPU model
IMAGE_WIDTH = 512
IMAGE_HEIGHT = 512
NUM_INFERENCE_STEPS = 50
GUIDANCE_SCALE = 7.5

# Default prompt if none provided
DEFAULT_PROMPT = (
    "a highly detailed fantasy map of an ancient kingdom, hand-drawn style, "
    "with mountains, rivers, forests, and cities, cinematic lighting"
)
