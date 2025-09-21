from flask import Flask, render_template, request

app = Flask(__name__)

# Main Pages
@app.route("/")
def index():
    return render_template("index.html")

@app.route("/services")
def services():
    return render_template("services.html")

@app.route("/about")
def about():
    return render_template("about.html")

@app.route("/contact", methods=["GET", "POST"])
def contact():
    if request.method == "POST":
        name = request.form["name"]
        email = request.form["email"]
        message = request.form["message"]
        # Later: send to email or store in DB
        print(f"New message from {name} ({email}): {message}")
    return render_template("contact.html")

@app.route("/blog")
def blog():
    return render_template("blog.html")


# Future Features (Placeholders for now)
@app.route("/academy")
def academy():
    return render_template("academy/coming_soon.html")

@app.route("/bug-bounty")
def bug_bounty():
    return render_template("bug_bounty/coming_soon.html")

@app.route("/soc-dashboard")
def soc_dashboard():
    return render_template("soc_dashboard/coming_soon.html")


if __name__ == "__main__":
    app.run(host="0.0.0.0", debug=True)  # host=0.0.0.0 makes it accessible externally
