# 🗺️ Atlas of Radahn — AI Fantasy Map Generator

Atlas of Radahn is a **Python-based local AI system** that generates detailed fantasy maps from text prompts using **Stable Diffusion**. It helps world-builders, writers, and gamers quickly visualize fantasy landscapes.

---

## 🔧 Quick Start

### 1) Create & activate a virtual environment (recommended)

**Windows (PowerShell):**

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

**macOS / Linux:**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 2) Install dependencies

```bash
pip install -r requirements.txt
```

**Key dependencies include:**

* `torch` — PyTorch for running Stable Diffusion
* `diffusers` — HuggingFace library for diffusion models
* `transformers` — tokenizer & model utilities
* `Flask` — backend web server
* `Pillow` — image saving and manipulation

---

### 3) Run the app

```bash
cd backend
python app.py
```

* Open your browser at [http://127.0.0.1:5000](http://127.0.0.1:5000)
* Enter a **map description prompt** and click **Generate Map**
* The generated map will appear in the browser and be saved to `backend/generated_maps/`

---

## 📂 Project Structure

```
Atlas-of-Radahn/
│
├── backend/
│   ├── app.py                 # Flask backend
│   ├── stable_diffusion.py    # SD map generation logic
│   ├── config.py              # Model & output settings
│   └── generated_maps/        # Folder for generated maps
│
├── frontend/
│   ├── index.html             # Web UI
│   ├── style.css              # Styling
│   ├── script.js              # Frontend JS
│   └── assets/
│       ├── images/            # Background, placeholder, favicon
│       └── favicon.ico
│
└── README.md
```

---

## 🎛️ Features

* Generates **high-quality fantasy maps** from descriptive prompts.
* Works **CPU-only** or with GPU for faster generation.
* Saves maps locally for later use.
* Simple **web interface using Flask**.
* Supports a **default prompt** for instant map generation.

---

## ❓ Usage Tips

* Longer, more descriptive prompts produce more detailed maps.
* Use GPU if available for faster generation; CPU-only is slower.
* Ensure `backend/generated_maps` exists for saving images.
* Replace placeholder images and background assets in `frontend/assets/images` for custom UI.

---

## ⚙️ Configurations (`backend/config.py`)

```python
# Path to SD model
SD_MODEL_PATH = "runwayml/stable-diffusion-v1-5"

# Output image size
IMAGE_WIDTH = 512
IMAGE_HEIGHT = 512

# Stable Diffusion parameters
NUM_INFERENCE_STEPS = 50
GUIDANCE_SCALE = 7.5

# Default prompt
DEFAULT_PROMPT = (
    "a highly detailed fantasy map of an ancient kingdom, hand-drawn style, "
    "with mountains, rivers, forests, and cities, cinematic lighting"
)
```

---

## 🧱 What this app is (and isn’t)

* ✅ Local AI fantasy map generator using Python and Stable Diffusion
* ✅ Web-based UI for prompt input and map display
* ❌ Not an online service or cloud-based map generator
* ❌ Not designed for real-time multiplayer editing or game integration

---

## 📄 License

MIT License © 2025

This project is provided "as is". Ensure compliance with the licenses of used libraries (`diffusers`, `torch`, etc.).
