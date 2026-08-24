from flask import Flask, render_template, request
import pandas as pd

app = Flask(__name__)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/analyze", methods=["POST"])
def analyze():

    file = request.files["dataset"]

    if file.filename == "":
        return "No file selected"

    if not file.filename.endswith(".csv"):
        return "Please upload a CSV file"

    df = pd.read_csv(file)

    rows = len(df)
    columns = len(df.columns)
    missing = int(df.isnull().sum().sum())
    duplicates = int(df.duplicated().sum())

    return render_template(
        "dashboard.html",
        rows=rows,
        columns=columns,
        missing=missing,
        duplicates=duplicates
    )


if __name__ == "__main__":
    app.run(debug=True)