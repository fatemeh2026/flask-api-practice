from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from flask_jwt_extended import JWTManager

db= SQLAlchemy()
migrate = Migrate()
jwt= JWTManager()

def create_app():
    app= Flask(__name__)
    app.config.from_object("config.Config")

    db.init_app(app)
    migrate.init_app(app,db)
    jwt.init_app(app)

    from app.auth import auth
    app.register_blueprint(auth)

    from app.notes import notes
    app.register_blueprint(notes)

    with app.app_context():
        from app.models import User, Note
        db.create_all()

    return app