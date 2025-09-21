from flask import Blueprint, render_template

academy_bp = Blueprint("bug_bounty", __name__, url_prefix="/academy")

@academy_bp.route("/")
def home():
    return render_template("bug_bounty/coming_soon.html")
