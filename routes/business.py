@hacker_bp.route("/dashboard")
@login_required
def dashboard():
    if current_user.role != "hacker":
        return redirect(url_for("auth.login"))
    programs = Program.query.filter_by(is_public=True).all()
    submissions = Submission.query.filter_by(hacker_id=current_user.id).all()
    return render_template("dashboard_hacker.html", programs=programs, submissions=submissions)

