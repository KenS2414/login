from flask import Blueprint, render_template, redirect, url_for, flash, request, current_app
from flask_login import LoginManager, login_user, logout_user, login_required, current_user

from .forms import LoginForm, RegisterForm, RequestResetForm, ResetPasswordForm
from .models import User, db
from .tokens import generate_token, verify_token
from datetime import datetime

auth_bp = Blueprint("auth", __name__, template_folder="../templates")
login_manager = LoginManager()
login_manager.login_view = "auth.login"


@login_manager.user_loader
def load_user(user_id: str):
    return User.query.get(int(user_id))


@auth_bp.route("/login", methods=["GET", "POST"])
def login():
    if current_user.is_authenticated:
        return redirect(url_for("index"))

    form = LoginForm()
    if form.validate_on_submit():
        user = User.query.filter_by(email=form.email.data).first()
        if user and user.check_password(form.password.data):
            if current_app.config.get("AUTH_REQUIRE_CONFIRMATION", True) and not user.is_confirmed:
                flash("Debes confirmar tu email antes de iniciar sesión.", "warning")
                return redirect(url_for("auth.resend_confirmation"))
            login_user(user, remember=form.remember.data)
            next_page = request.args.get("next")
            return redirect(next_page or url_for("index"))
        flash("Credenciales inválidas", "danger")
    return render_template("auth/login.html", form=form)


@auth_bp.route("/logout")
@login_required
def logout():
    logout_user()
    flash("Sesión cerrada", "info")
    return redirect(url_for("auth.login"))


@auth_bp.route("/register", methods=["GET", "POST"])
def register():
    if current_user.is_authenticated:
        return redirect(url_for("index"))
    form = RegisterForm()
    if form.validate_on_submit():
        if User.query.filter_by(email=form.email.data).first():
            flash("El email ya está registrado", "warning")
        else:
            user = User(email=form.email.data)
            user.set_password(form.password.data)
            db.session.add(user)
            db.session.commit()
            if current_app.config.get("AUTH_REQUIRE_CONFIRMATION", True):
                token = generate_token(user.email, salt="confirm")
                confirm_url = url_for("auth.confirm_email", token=token, _external=True)
                # En dev, mostramos el enlace; en prod se enviaría por email
                flash(f"Confirma tu cuenta con este enlace: {confirm_url}", "info")
                return redirect(url_for("auth.login"))
            else:
                flash("Registro exitoso. Ahora puedes iniciar sesión.", "success")
                return redirect(url_for("auth.login"))
    return render_template("auth/register.html", form=form)


@auth_bp.route("/confirm/<token>")
def confirm_email(token: str):
    try:
        email = verify_token(token, salt="confirm", max_age=current_app.config["CONFIRM_TOKEN_MAX_AGE"])
    except Exception:
        flash("Enlace de confirmación inválido o expirado.", "danger")
        return redirect(url_for("auth.resend_confirmation"))
    user = User.query.filter_by(email=email).first()
    if not user:
        flash("Usuario no encontrado.", "danger")
        return redirect(url_for("auth.register"))
    if not user.is_confirmed:
        user.is_confirmed = True
        user.confirmed_at = datetime.utcnow()
        db.session.commit()
        flash("Email confirmado. Ya puedes iniciar sesión.", "success")
    else:
        flash("El email ya estaba confirmado.", "info")
    return redirect(url_for("auth.login"))


@auth_bp.route("/resend-confirmation", methods=["GET", "POST"])
def resend_confirmation():
    if request.method == "POST":
        email = request.form.get("email")
        user = User.query.filter_by(email=email).first()
        if user:
            token = generate_token(user.email, salt="confirm")
            confirm_url = url_for("auth.confirm_email", token=token, _external=True)
            flash(f"Nuevo enlace de confirmación: {confirm_url}", "info")
        else:
            flash("No se encontró usuario con ese email.", "warning")
        return redirect(url_for("auth.login"))
    return render_template("auth/resend.html")


@auth_bp.route("/forgot", methods=["GET", "POST"])
def forgot_password():
    if current_user.is_authenticated:
        return redirect(url_for("index"))
    form = RequestResetForm()
    if form.validate_on_submit():
        user = User.query.filter_by(email=form.email.data).first()
        if user:
            token = generate_token(user.email, salt="reset")
            reset_url = url_for("auth.reset_password", token=token, _external=True)
            flash(f"Enlace de recuperación (dev): {reset_url}", "info")
        flash("Si el email existe, se enviará un enlace de recuperación.", "info")
        return redirect(url_for("auth.login"))
    return render_template("auth/forgot.html", form=form)


@auth_bp.route("/reset/<token>", methods=["GET", "POST"])
def reset_password(token: str):
    try:
        email = verify_token(token, salt="reset", max_age=current_app.config["RESET_TOKEN_MAX_AGE"])
    except Exception:
        flash("Enlace inválido o expirado.", "danger")
        return redirect(url_for("auth.forgot_password"))
    user = User.query.filter_by(email=email).first()
    if not user:
        flash("Usuario no encontrado.", "danger")
        return redirect(url_for("auth.register"))
    form = ResetPasswordForm()
    if form.validate_on_submit():
        user.set_password(form.password.data)
        db.session.commit()
        flash("Contraseña actualizada. Inicia sesión.", "success")
        return redirect(url_for("auth.login"))
    return render_template("auth/reset.html", form=form)
