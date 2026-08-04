from flask import Flask, render_template, request, Response
from detector import analyze_email
from ml_detector import predict_email_ml
from report_generator import generate_report_data

app = Flask(__name__)

latest_report = ""


@app.route("/", methods=["GET"])
def home():
    return render_template("index.html")


@app.route("/analyze", methods=["POST"])
def analyze():
    global latest_report

    email_text = request.form.get("email_text", "")

    if not email_text.strip():
        return render_template(
            "index.html",
            error="Please paste an email before analyzing."
        )

    rule_result = analyze_email(email_text)
    ml_result = predict_email_ml(email_text)
    report_data = generate_report_data(email_text, rule_result, ml_result)

    latest_report = report_data["text_report"]

    return render_template(
        "result.html",
        email_text=email_text,
        result=rule_result,
        ml_result=ml_result,
        report_data=report_data
    )


@app.route("/download-report", methods=["GET"])
def download_report():
    if not latest_report:
        return "No report available. Please analyze an email first.", 400

    return Response(
        latest_report,
        mimetype="text/plain",
        headers={
            "Content-Disposition": "attachment; filename=phishguard_report.txt"
        }
    )


if __name__ == "__main__":
    import os
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
