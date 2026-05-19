from flask import Flask

def create_app(config='config.DevelopmentConfig'):
    app = Flask(__name__)
    app.config.from_object(config)

    from .extensions import db, login_manager
    db.init_app(app)
    login_manager.init_app(app)

    from .routes.main import main_bp
    app.register_blueprint(main_bp)

    return app