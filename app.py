
from flask import Flask
from config import Config
from models import db, login_manager

from models.user import User
from models.expense import Expense
from models.income import Income
from models.budget import Budget

from routes.auth import auth_bp
from routes.expenses import expenses_bp
from routes.income import income_bp
from routes.budget import budget_bp
from routes.dashboard import dashboard_bp


def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    db.init_app(app)
    login_manager.init_app(app)

    app.register_blueprint(auth_bp)
    app.register_blueprint(expenses_bp)
    app.register_blueprint(income_bp)
    app.register_blueprint(budget_bp)
    app.register_blueprint(dashboard_bp)

    with app.app_context():
        db.create_all()

    return app


app = create_app()


if __name__ == "__main__":
    app.run(debug=True)
