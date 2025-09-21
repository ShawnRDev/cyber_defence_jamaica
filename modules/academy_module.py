from flask import Blueprint, render_template

academy_bp = Blueprint("academy", __name__, url_prefix="/academy")

@academy_bp.route("/")
def home():
    return render_template("academy/coming_soon.html")
