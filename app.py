from flask import Flask, render_template
from services.decision_engine import hybrid_decision

app = Flask(__name__)

@app.route("/")
def home():
    try:
        # Dataset path
        file_path = "data/tanker_logs.csv"

        # Run hybrid system
        df = hybrid_decision(file_path)

        # Convert to HTML table
        table = df.to_html(classes='table', index=False)

        return render_template("index.html", table=table)

    except Exception as e:
        return f"❌ Error: {e}"


if __name__ == "__main__":
    app.run(debug=True)