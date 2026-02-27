# AICTE-AI-Academic-Assistant
An AI-powered web application that converts lecture recordings into structured study materials including transcripts, summaries, and quiz questions.

This project was developed as part of the AICTE AI Internship Capstone Project and demonstrates the practical integration of Speech Recognition and Natural Language Processing (NLP) techniques.
 Features
 Speech-to-Text conversion using OpenAI Whisper (local model)
 Automatic lecture summarization using Transformer models
 Auto-generated quiz questions for revision
 User-friendly Flask web interface
Drag-and-drop audio upload
Fully offline execution (No API dependency)

🛠️ Tech Stack

Python

Flask

OpenAI Whisper

Hugging Face Transformers

HTML, CSS, JavaScript

FFmpeg

Virtual Environment (venv)

 How It Works

The user uploads a lecture audio file.

FFmpeg processes the audio format.

Whisper converts speech into text.

The transcript is summarized using a Transformer-based NLP model.

Quiz questions are generated from the summary.

Results are displayed in the web interface.

📦 Installation Guide
1️. Clone the Repository
git clone https://github.com/your-username/AI-Academic-Assistant.git
cd AI-Academic-Assistant
2️.Create Virtual Environment
python -m venv venv

Activate:

Windows (PowerShell)

venv\Scripts\activate

Mac/Linux

source venv/bin/activate
3️.Install Dependencies
pip install -r requirements.txt

If requirements.txt not created, install manually:

pip install flask openai-whisper torch transformers sentencepiece
4. Install FFmpeg (Required)

Download from:
https://ffmpeg.org/

Add FFmpeg to system PATH.

Verify installation:

ffmpeg -version
5️. Run the Application
python app.py

Open browser:

http://127.0.0.1:5000

Project Structure
AI-Academic-Assistant
│
├── app.py
├── templates/
│   └── index.html
├── static/
│   └── style.css
├── uploads/
├── venv/
└── README.md
 Output

Accurate transcript generation

Concise AI-generated summary

Automatically generated quiz questions

Interactive web-based UI
 Future Scope

Multiple-choice quiz generation

Flashcard generator

PDF download option

Cloud deployment

User login & history tracking

Multi-language support

 References

OpenAI Whisper
https://github.com/openai/whisper

Hugging Face Transformers
https://huggingface.co/docs/transformers

Flask Documentation
https://flask.palletsprojects.com/

Python Official Website
https://www.python.org/

 Author

Yoshitha
CSE Department
AICTE AI Internship Capstone Project
