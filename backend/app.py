from flask import Flask, render_template, request, send_file
from stable_diffusion import generate_map
from config import OUTPUT_DIR
import os

app = Flask(
    __name__,
    template_folder="../frontend",
    static_folder="../frontend",
    static_url_path=""  # Serve static files from root
)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/generate', methods=['POST'])
def generate():
    prompt = request.form.get('prompt')
    if not prompt:
        return "No prompt provided", 400

    # Safe filename
    safe_prompt = "".join([c if c.isalnum() or c in "_-" else "_" for c in prompt])
    output_path = os.path.join(OUTPUT_DIR, f"{safe_prompt}.png")

    try:
        generate_map(prompt, output_path)
        return send_file(output_path, mimetype='image/png')
    except Exception as e:
        print(f"Error generating map: {e}")
        return "Server error while generating map", 500

if __name__ == '__main__':
    app.run(debug=True)
