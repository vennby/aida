from flask import Flask, request, jsonify, render_template, session, redirect, url_for, flash
from config import Config

app = Flask(__name__)
app.config.from_object(Config)

@app.route('/')
def index():
    return render_template('dashboard.html')

@app.route('/dashboard')
def dashboard():
    return render_template('dashboard.html')

@app.route("/aida", methods=["GET", "POST"])
def ask_aida():
    if request.method == "POST":
        user_message = request.form.get("message")
        # Example: Append to conversation
        session.setdefault("messages", [])
        session["messages"].append({"sender": "user", "text": user_message})
        # Dummy AI reply
        session["messages"].append({
            "sender": "ai",
            "text": "Here’s the bar chart you requested.",
            "image_url": url_for('static', filename='images/bar_chart.png')
        })
        session.modified = True
        return redirect(url_for("ask_aida"))

    return render_template(
        "aida.html",
        messages=session.get("messages", []),
        current_project="Employment Project"
    )


@app.route("/projects")
def projects():
    projects_data = [
        {
            "title": "Employment Sectors 2021-22",
            "data_source_name": "MoSPI",
            "data_source_url": "https://example.com/mospi",
            "date": "yesterday"
        },
        {
            "title": "MGNREGA data 2023",
            "data_source_name": "OGD",
            "data_source_url": "https://example.com/ogd",
            "date": "14/07/25"
        },
        {
            "title": "COVID-19 vaccine data analysis",
            "data_source_name": "MoSPI",
            "data_source_url": "https://example.com/mospi",
            "date": "09/08/24"
        },
        {
            "title": "My Project",
            "data_source_name": "OGD",
            "data_source_url": "https://example.com/ogd",
            "date": "23/01/23"
        }
    ]
    return render_template("projects.html", projects=projects_data)

@app.route('/sandbox')
def sandbox():
    return render_template('sandbox.html')

@app.route('/profile')
def profile():
    return render_template('profile.html')

if __name__ == '__main__':
    app.run()