from flask import Flask, render_template, request

app = Flask(__name__)

# ==========================
# Main Pages
# ==========================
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
        name = request.form.get("name")
        email = request.form.get("email")
        message = request.form.get("message")
        # Placeholder: send to email or store in DB
        print(f"New message from {name} ({email}): {message}")
    return render_template("contact.html")

@app.route("/blog")
def blog():
    return render_template("blog.html")

# ==========================
# Service Pages
# ==========================
@app.route("/services/bug_bounty")
def bug_bounty():
    return render_template("bug_bounty.html")

@app.route("/services/soc_monitoring")
def soc_monitoring():
    return render_template("soc_monitoring.html")

@app.route("/services/penetration_testing")
def penetration_testing():
    return render_template("penetration_testing.html")

@app.route("/services/compliance_audits")
def compliance_audits():
    return render_template("compliance_audits.html")

@app.route("/services/cyber_academy")
def cyber_academy():
    return render_template("cyber_academy.html")

@app.route("/services/standards_compliance")
def standards_compliance():
    return render_template("standards_compliance.html")

# ==========================
# Placeholder / Coming Soon Pages
# ==========================
@app.route("/bug-bounty")
def bug_bounty_coming():
    return render_template("bug_bounty/coming_soon.html")

@app.route("/soc-dashboard")
def soc_dashboard():
    return render_template("soc_dashboard/coming_soon.html")

# ==========================
# Run the App
# ==========================
if __name__ == "__main__":
    app.run(host="0.0.0.0", debug=True)
