from flask import Flask, render_template
from .auth import auth_bp, login_manager
from .models import db, User
from flask_migrate import Migrate
from .forms import LoginForm
from config import DevConfig
from flask_login import login_required, current_user
import click


def create_app(config_class=DevConfig):
    # Use project-level templates/static directories
    app = Flask(__name__, template_folder="../templates", static_folder="../static")
    app.config.from_object(config_class)

    # Init login manager
    login_manager.init_app(app)
    # Init database
    db.init_app(app)
    Migrate(app, db)

    @app.cli.command("seed")
    @click.option("--demo", is_flag=True, default=True, help="Agregar usuario demo")
    def seed_cmd(demo):
        """Sembrar datos iniciales (solo desarrollo)."""
        if demo:
            if not User.query.filter_by(email="user@example.com").first():
                u = User(email="user@example.com")
                u.set_password("secret123")
                db.session.add(u)
                db.session.commit()
                click.echo("Usuario demo creado: user@example.com / secret123")
            else:
                click.echo("Usuario demo ya existe")

    # Register blueprints
    app.register_blueprint(auth_bp, url_prefix="/auth")

    @app.route("/")
    def index():
        return render_template("index.html")

    @app.route("/dashboard")
    @login_required
    def dashboard():
        return render_template("dashboard.html", user=current_user)

    # Error handlers
    @app.errorhandler(404)
    def not_found(e):
        return render_template("errors/404.html"), 404

    @app.errorhandler(500)
    def server_error(e):
        return render_template("errors/500.html"), 500

    return app
