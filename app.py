from flask import Flask, render_template, request, redirect

app = Flask(__name__)

tickets = []

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        name = request.form.get("name")
        issue = request.form.get("issue")
        priority = request.form.get("priority")

        tickets.append({
            "name": name,
            "issue": issue,
            "priority": priority,
            "status": "Open"
        })

        return redirect("/")

    return render_template("index.html", tickets=tickets)

@app.route("/health")
def health():
    return {"status": "healthy"}

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)