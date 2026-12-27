from datetime import date

from flask import Blueprint, render_template, request
from flask_login import login_required, current_user
from sqlalchemy import func

from models.expense import Expense

dashboard_bp = Blueprint("dashboard", __name__)


@dashboard_bp.route("/")
@login_required
def index():
    today = date.today()

    month = request.args.get("month", today.strftime("%Y-%m"))
    category = request.args.get("category", "")

    try:
        selected_date = date.fromisoformat(month + "-01")
    except ValueError:
        selected_date = today.replace(day=1)
        month = selected_date.strftime("%Y-%m")

    query = Expense.query.filter_by(user_id=current_user.id)

    query = query.filter(
        func.strftime("%Y-%m", Expense.date) == month
    )

    if category:
        query = query.filter_by(category=category)

    expenses = query.order_by(Expense.date.desc()).all()

    total_spending = sum(expense.amount for expense in expenses)

    category_totals = (
        Expense.query.with_entities(
            Expense.category,
            func.sum(Expense.amount)
        )
        .filter(
            Expense.user_id == current_user.id,
            func.strftime("%Y-%m", Expense.date) == month
        )
        .group_by(Expense.category)
        .all()
    )

    chart_labels = [item[0] for item in category_totals]
    chart_values = [float(item[1]) for item in category_totals]

    return render_template(
        "dashboard.html",
        expenses=expenses,
        total_spending=total_spending,
        chart_labels=chart_labels,
        chart_values=chart_values,
        selected_month=month,
        selected_category=category
    )