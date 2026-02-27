from flask import Flask, render_template, request
import whisper
import os
from transformers import pipeline
import random

app = Flask(__name__)

# Setup upload folder
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
UPLOAD_FOLDER = os.path.join(BASE_DIR, "uploads")
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

# Load Whisper model (Speech to Text)
speech_model = whisper.load_model("base")

# Load Summarization model (Lightweight)
summarizer = pipeline(
    "summarization",
    model="sshleifer/distilbart-cnn-12-6"
)

# Quiz Generator Function
def generate_quiz(text):
    sentences = text.split(".")
    questions = []

    for sentence in sentences[:5]:
        words = sentence.strip().split()
        if len(words) > 5:
            blank_index = random.randint(1, len(words) - 2)
            answer = words[blank_index]
            words[blank_index] = "_____"
            question = " ".join(words)

            questions.append({
                "question": question,
                "answer": answer
            })

    return questions


@app.route("/", methods=["GET", "POST"])
def home():
    transcript = ""
    summary = ""
    quiz = []

    if request.method == "POST":
        if "audio" in request.files:
            audio = request.files["audio"]

            if audio.filename != "":
                filepath = os.path.join(app.config["UPLOAD_FOLDER"], audio.filename)
                audio.save(filepath)

                # 1️⃣ Speech to Text
                result = speech_model.transcribe(filepath)
                transcript = result["text"]

                # 2️⃣ Generate Summary
                if len(transcript) > 100:
                    summary_result = summarizer(
                        transcript,
                        max_length=130,
                        min_length=30,
                        do_sample=False
                    )
                    summary = summary_result[0]["summary_text"]

                    # 3️⃣ Generate Quiz from Summary
                    quiz = generate_quiz(summary)

    return render_template(
        "index.html",
        transcript=transcript,
        summary=summary,
        quiz=quiz
    )


if __name__ == "__main__":
    app.run(debug=True)