
from flask import Flask, render_template, request
from analyzer import analyze_task

app = Flask(__name__)


@app.route("/", methods=["GET", "POST"])
def home():
    result = None
    error = None

    if request.method == "POST":
        level = request.form.get("level", "").strip()
        task = request.form.get("task", "").strip()

        if level not in ["Low", "Medium", "High"]:
            error = "Please select a valid criticality level."

        elif not task:
            error = "Please enter a task description."

        else:
            try:
                result = analyze_task(level, task)

            except Exception:
                app.logger.exception("Gemini analysis failed")
                error = (
                    "Unable to analyze your task right now. "
                    "Please check your API configuration and try again."
                )

    return render_template(
        "index.html",
        result=result,
        error=error
    )


if __name__ == "__main__":
    app.run(debug=False)
