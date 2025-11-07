from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from config import Config

db = SQLAlchemy()

def create_app():
    app = Flask(__name__, template_folder='templates', static_folder='static')
    app.config.from_object(Config)
    db.init_app(app)

    # register blueprints
    from .routes.auth import auth_bp
    from .routes.theloai import theloai_bp
    from .routes.thu import thu_bp
    from .routes.chi import chi_bp
    from .routes.vayno import vayno_bp
    from .routes.thongke import thongke_bp

    app.register_blueprint(auth_bp)
    app.register_blueprint(theloai_bp, url_prefix='/theloai')
    app.register_blueprint(thu_bp, url_prefix='/khoanthu')
    app.register_blueprint(chi_bp, url_prefix='/khoanchi')
    app.register_blueprint(vayno_bp, url_prefix='/vayno')
    app.register_blueprint(thongke_bp, url_prefix='/thongke')

    # import models so they are registered with SQLAlchemy
    from .models import user, theloai, khoanthu, khoanchi, khoanvay, khoanno

    @app.cli.command('initdb')
    def initdb():
        db.create_all()
        print("Database tables created.")

    return app
