import os
from datetime import datetime

from flask import Flask, redirect, render_template, request, session, url_for
from PyPDF2 import PdfReader
from werkzeug.utils import secure_filename

from ai_interview_simulator import (
    get_performance_details,
    get_questions,
    get_resume_analysis,
)


app = Flask(__name__)
app.secret_key = "ai_interview_simulator_secret_key"
app.config["MAX_CONTENT_LENGTH"] = 5 * 1024 * 1024


def get_report_files():
    reports = []

    for file_name in os.listdir():
        if file_name.endswith("_interview_report.txt") or file_name.endswith(
            "_resume_report.txt"
        ):
            reports.append(file_name)

    return sorted(reports)


def extract_pdf_text(pdf_file):
    text = ""

    try:
        reader = PdfReader(pdf_file)

        for page in reader.pages:
            page_text = page.extract_text()
            if page_text:
                text += page_text + "\n"
    except Exception:
        text = ""

    return text


def save_web_report(
    candidate_name,
    category,
    total_score,
    max_score,
    performance,
    answers,
):
    safe_name = candidate_name.replace(" ", "_")
    time_stamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    file_name = f"{safe_name}_{time_stamp}_interview_report.txt"

    with open(file_name, "w", encoding="utf-8") as file:
        file.write("AI Interview Simulator Report\n")
        file.write("=" * 40 + "\n")
        file.write(f"Candidate Name: {candidate_name}\n")
        file.write(f"Category: {category}\n")
        file.write(f"Final Score: {total_score}/{max_score}\n")
        file.write(f"Percentage: {performance['percentage']:.2f}%\n")
        file.write(f"Performance Level: {performance['level']}\n")
        file.write(f"Feedback: {performance['feedback']}\n")
        file.write(f"Suggested Improvement Area: {performance['improvement']}\n")
        file.write("\nQuestion-wise Report\n")
        file.write("-" * 40 + "\n")

        for index, record in enumerate(answers, start=1):
            file.write(f"Q{index}. {record['question']}\n")
            file.write(f"Selected Answer: {record['selected_answer']}\n")
            file.write(f"Correct Answer: {record['correct_answer']}\n")
            file.write(f"Score: {record['score']}/{record['max_score']}\n\n")

    return file_name


def save_resume_report(uploaded_file_name, analysis):
    safe_name = secure_filename(uploaded_file_name)
    if not safe_name:
        safe_name = "resume"

    name_without_extension = os.path.splitext(safe_name)[0]
    time_stamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    file_name = f"{name_without_extension}_{time_stamp}_resume_report.txt"

    with open(file_name, "w", encoding="utf-8") as file:
        file.write("Resume Analyzer Report\n")
        file.write("=" * 40 + "\n")
        file.write(f"Uploaded File Name: {uploaded_file_name}\n")
        file.write(f"Resume Score: {analysis['resume_score']}/100\n")
        file.write("\nSkills Found\n")
        file.write("-" * 40 + "\n")
        if analysis["found_keywords"]:
            file.write(", ".join(analysis["found_keywords"]) + "\n")
        else:
            file.write("No matching skills found.\n")

        file.write("\nMissing Important Skills\n")
        file.write("-" * 40 + "\n")
        if analysis["missing_skills"]:
            file.write(", ".join(analysis["missing_skills"]) + "\n")
        else:
            file.write("No important skills missing.\n")

        file.write("\nSuitable Job Roles\n")
        file.write("-" * 40 + "\n")
        if analysis["suggested_roles"]:
            for index, role in enumerate(analysis["suggested_roles"], start=1):
                file.write(f"{index}. {role}\n")
        else:
            file.write("No suitable job roles found.\n")

        file.write("\nImprovement Suggestions\n")
        file.write("-" * 40 + "\n")
        for index, suggestion in enumerate(analysis["suggestions"], start=1):
            file.write(f"{index}. {suggestion}\n")

    return file_name


@app.route("/")
def dashboard():
    return render_template("dashboard.html")


@app.route("/start", methods=["GET", "POST"])
def start_interview():
    questions = get_questions()

    if request.method == "POST":
        candidate_name = request.form.get("candidate_name", "").strip()
        category = request.form.get("category", "")

        if candidate_name and category in questions:
            session["candidate_name"] = candidate_name
            session["category"] = category
            session["question_index"] = 0
            session["answers"] = []
            return redirect(url_for("interview_question"))

    return render_template("start.html", categories=list(questions.keys()))


@app.route("/interview", methods=["GET", "POST"])
def interview_question():
    questions_data = get_questions()
    category = session.get("category")
    question_index = session.get("question_index", 0)

    if not category:
        return redirect(url_for("start_interview"))

    questions = questions_data[category]

    if request.method == "POST":
        selected_answer = request.form.get("answer", "")
        current_question = questions[question_index]
        correct_answer = current_question["answer"]
        question_score = current_question.get("score", 1)
        score = question_score if selected_answer == correct_answer else 0

        answers = session.get("answers", [])
        answers.append(
            {
                "question": current_question["question"],
                "selected_answer": selected_answer,
                "correct_answer": correct_answer,
                "score": score,
                "max_score": question_score,
            }
        )

        session["answers"] = answers
        session["question_index"] = question_index + 1

        if session["question_index"] >= len(questions):
            return redirect(url_for("interview_result"))

        return redirect(url_for("interview_question"))

    current_question = questions[question_index]
    progress = int(((question_index + 1) / len(questions)) * 100)

    return render_template(
        "interview.html",
        question=current_question,
        question_number=question_index + 1,
        total_questions=len(questions),
        progress=progress,
        category=category,
    )


@app.route("/result")
def interview_result():
    candidate_name = session.get("candidate_name")
    category = session.get("category")
    answers = session.get("answers", [])

    if not candidate_name or not category or not answers:
        return redirect(url_for("start_interview"))

    total_score = 0
    for answer in answers:
        total_score += answer["score"]

    max_score = 0
    for answer in answers:
        max_score += answer["max_score"]

    performance = get_performance_details(total_score, max_score)
    report_file = save_web_report(
        candidate_name, category, total_score, max_score, performance, answers
    )

    session.pop("candidate_name", None)
    session.pop("category", None)
    session.pop("question_index", None)
    session.pop("answers", None)

    return render_template(
        "result.html",
        candidate_name=candidate_name,
        category=category,
        total_score=total_score,
        max_score=max_score,
        percentage=performance["percentage"],
        performance_level=performance["level"],
        feedback=performance["feedback"],
        improvement_area=performance["improvement"],
        report_file=report_file,
        answers=answers,
    )


@app.route("/resume", methods=["GET", "POST"])
def resume_analyzer():
    analysis = None
    uploaded_file_name = ""
    report_file = ""
    error_message = ""

    if request.method == "POST":
        resume_file = request.files.get("resume_file")

        if not resume_file or not resume_file.filename:
            error_message = "Please upload a PDF resume file."
        elif not resume_file.filename.lower().endswith(".pdf"):
            error_message = "Only PDF files are allowed."
        else:
            uploaded_file_name = resume_file.filename
            resume_text = extract_pdf_text(resume_file)

            if resume_text.strip():
                analysis = get_resume_analysis(resume_text)
                report_file = save_resume_report(uploaded_file_name, analysis)
            else:
                error_message = "Could not read text from this PDF. Please upload a text-based resume PDF."

    return render_template(
        "resume.html",
        analysis=analysis,
        uploaded_file_name=uploaded_file_name,
        report_file=report_file,
        error_message=error_message,
        submitted=request.method == "POST",
    )


@app.route("/reports")
def reports():
    report_files = get_report_files()
    return render_template("reports.html", reports=report_files)


@app.route("/reports/<file_name>")
def view_report(file_name):
    if file_name not in get_report_files():
        return redirect(url_for("reports"))

    with open(file_name, "r", encoding="utf-8") as file:
        report_content = file.read()

    return render_template(
        "view_report.html", file_name=file_name, report_content=report_content
    )


@app.route("/logout")
def logout():
    session.clear()
    return render_template("logout.html")


if __name__ == "__main__":
    app.run(debug=False)
