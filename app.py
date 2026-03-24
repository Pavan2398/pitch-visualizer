from flask import Flask, render_template, request
from services.segmentation import segment_text
from services.prompt_engineer import enhance_prompt
from services.image_generator import generate_image
from config import Config

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        text = request.form["text"]
        style = request.form.get("style", Config.STYLE)

        segments = segment_text(text)

        storyboard = []

        for seg in segments:
            prompt = enhance_prompt(seg, style)
            image = generate_image(prompt)

            storyboard.append({
                "text": seg,
                "prompt": prompt,
                "image": image
            })

        return render_template("storyboard.html", storyboard=storyboard)

    return render_template("index.html")


if __name__ == "__main__":
    app.run(debug=True)