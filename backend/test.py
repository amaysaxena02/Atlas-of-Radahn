from stable_diffusion import generate_map
from config import OUTPUT_DIR
import os

# Test prompt
prompt = "a highly detailed fantasy map of Elden Ring style world"

# Safe filename
safe_prompt = "".join([c if c.isalnum() or c in "_-" else "_" for c in prompt])
output_path = os.path.join(OUTPUT_DIR, f"{safe_prompt}.png")

# Generate map
generate_map(prompt, output_path)
print(f"Map generated at: {output_path}")
