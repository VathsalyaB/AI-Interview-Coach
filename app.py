from dotenv import load_dotenv
import os
from evaluator import evaluate
load_dotenv()
from flask import Flask, render_template, request, session
import os

from resume_parser import extract_text
from interview import generate_questions

app = Flask(__name__)
app.secret_key = "interviewcoach123"

UPLOAD_FOLDER = "uploads"
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

os.makedirs(UPLOAD_FOLDER, exist_ok=True)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/upload", methods=["POST"])
def upload():

    if "resume" not in request.files:
        return "No file uploaded"

    file = request.files["resume"]

    if file.filename == "":
        return "No file selected"

    filepath = os.path.join(app.config["UPLOAD_FOLDER"], file.filename)
    file.save(filepath)

    resume_text = extract_text(filepath)

    questions = generate_questions(resume_text)
    question_list = [
    q.strip()
    for q in questions.split("\n")
    if q.strip()
]

    session["questions"] = question_list
    session["current"] = 0
    session["feedback"] = []

    question_list = questions.split("\n")

    first_question = ""

    for q in question_list:
        if q.strip():
            first_question = q
            break

    return render_template(
    "interview.html",
    question=question_list[0],
    question_no=1,
    total=len(question_list)
)
@app.route("/evaluate", methods=["POST"])
def evaluate_answer():

    question = request.form["question"]
    answer = request.form["answer"]

    feedback = evaluate(question, answer)

    session["feedback"].append(feedback)

    session["current"] += 1

    current = session["current"]
    questions = session["questions"]

    if current < len(questions):

        return render_template(
            "interview.html",
            question=questions[current],
            question_no=current + 1,
            total=len(questions)
        )

    return render_template(
        "report.html",
        feedbacks=session["feedback"]
    )

if __name__ == "__main__":
    app.run(debug=True)
    