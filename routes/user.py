from flask import Blueprint, render_template, request, session, redirect, url_for
from database import get_db
from werkzeug.utils import secure_filename
import os

user_bp = Blueprint("user", __name__, url_prefix="/user")

UPLOAD_FOLDER = "static/uploads"

 #================= PROFILE =================
@user_bp.route("/profile")
def profile():
    if "user_id" not in session:
        return redirect(url_for("auth.login"))

    db = get_db()
    user = db.execute(
        "SELECT * FROM users WHERE id=?",
        (session["user_id"],)
    ).fetchone()

    return render_template("profile.html", user=user)

# ================= DASHBOARD =================


@user_bp.route("/dashboard")
def dashboard():
    if "user_id" not in session:
        return redirect(url_for("auth.login"))

    db = get_db()
    user = db.execute(
        "SELECT * FROM users WHERE id=?",
        (session["user_id"],)
    ).fetchone()

    return render_template("dashboard.html", user=user)


# ================= RESUME FORM =================
@user_bp.route("/resume", methods=["GET", "POST"])
def resume():
    if "user_id" not in session:
        return redirect(url_for("auth.login"))

    if request.method == "POST":

        name = request.form.get("name")
        email = request.form.get("email")
        phone = request.form.get("phone")
        location = request.form.get("location")
        title = request.form.get("title")
        about = request.form.get("about")
        job_title = request.form.get("job_title")
        job_duration = request.form.get("job_duration")
        skills = request.form.get("skills")
        education = request.form.get("education")
        experience = request.form.get("experience")

        # ===== PHOTO UPLOAD =====
        photo = request.files.get("photo")
        filename = None

        if photo and photo.filename != "":
            filename = secure_filename(photo.filename)
            photo.save(os.path.join(UPLOAD_FOLDER, filename))

        db = get_db()
        db.execute("""
            INSERT INTO resumes (
                user_id, name, email, phone, location,
                photo, title, about,
                skills, education,
                job_title, job_duration, experience
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            session["user_id"],
            name, email, phone, location,
            filename, title, about,
            skills, education,
            job_title, job_duration, experience
        ))

        db.commit()

        return redirect(url_for("user.preview"))

    return render_template("resume_form.html", data={})


# ================= PREVIEW =================
@user_bp.route("/preview")
def preview():
    user_id = session.get("user_id")

    if not user_id:
        return redirect(url_for("auth.login"))

    template = request.args.get("template", "template1")

    allowed_templates = ["template1", "template2", "template3"]
    if template not in allowed_templates:
        template = "template1"

    db = get_db()
    resume = db.execute(
        "SELECT * FROM resumes WHERE user_id=? ORDER BY id DESC LIMIT 1",
        (user_id,)
    ).fetchone()

    template_file = f"resume_template/preview_{template}.html"

    return render_template(template_file, resume=resume)


# ================= REDIRECTS =================
@user_bp.route("/register")
def register():
    return redirect(url_for("auth.register"))


@user_bp.route("/login")
def login():
    return redirect(url_for("auth.login"))
