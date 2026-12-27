
from datetime import datetime

from models import db


class Budget(db.Model):
    id = db.Column(db.Integer, primary_key=True)

    month = db.Column(db.String(7), nullable=False)
    amount = db.Column(db.Float, nullable=False)

    created_at = db.Column(
        db.DateTime,
        default=datetime.utcnow
    )

    user_id = db.Column(
        db.Integer,
        db.ForeignKey("user.id"),
        nullable=False
    )

    __table_args__ = (
        db.UniqueConstraint(
            "user_id",
            "month",
            name="unique_user_month_budget"
        ),
    )
