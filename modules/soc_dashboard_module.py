from flask import Blueprint, render_template

academy_bp = Blueprint("soc_dashboard_module", __name__, url_prefix="/academy")

@academy_bp.route("/")
def home():
    return render_template("soc_dashboard_module/coming_soon.html")
