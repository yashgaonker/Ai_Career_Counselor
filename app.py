from flask import Flask, redirect

from database import init_db

from routes.auth import auth_bp
from routes.user import user_bp
# from routes.ocr import ocr_bp
# from routes.ocr_resume import ocr_resume_bp
from flask import render_template
from routes.career import career_bp


app = Flask(__name__)
app.config.from_object("config")
app.config['UPLOAD_FOLDER'] = 'static/uploads'


# app.register_blueprint(ocr_resume_bp)
app.register_blueprint(auth_bp)
app.register_blueprint(user_bp)
app.register_blueprint(career_bp)
# app.register_blueprint(ocr_bp)


@app.route("/")
def home():
    return redirect("/auth/login")


@app.route("/")
def dashboard():
    return render_template("dashboard.html")



if __name__ == "__main__":
    init_db()
    app.run(debug=True)
