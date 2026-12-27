
from datetime import date

from flask import Blueprint, render_template, request
from flask_login import login_required, current_user
from sqlalchemy import func

from models.expense import Expense
from models.income import Income
from models.budget import Budget

dashboard_bp = Blueprint("dashboard", __name__)


@dashboard_bp.route("/")
@login_required
def index():
    today = date.today()

    month = request.args.get("month", today.strftime("%Y-%m"))
    category = request.args.get("category", "")
    start_date = request.args.get("start_date", "")
    end_date = request.args.get("end_date", "")

    try:
        date.fromisoformat(month + "-01")
    except ValueError:
        month = today.strftime("%Y-%m")

    try:
        start = date.fromisoformat(start_date) if start_date else None
        end = date.fromisoformat(end_date) if end_date else None
        if start and end and start > end:
            start, end = None, None
            start_date, end_date = "", ""
    except ValueError:
        start = end = None
        start_date, end_date = "", ""

    monthly_total = (
        Expense.query.with_entities(
            func.coalesce(func.sum(Expense.amount), 0)
        )
        .filter(
            Expense.user_id == current_user.id,
            func.strftime("%Y-%m", Expense.date) == month
        )
        .scalar()
    )

    expense_query = Expense.query.filter_by(user_id=current_user.id)
    expense_query = expense_query.filter(
        func.strftime("%Y-%m", Expense.date) == month
    )

    if category:
        expense_query = expense_query.filter_by(category=category)

    if start:
        expense_query = expense_query.filter(Expense.date >= start)

    if end:
        expense_query = expense_query.filter(Expense.date <= end)

    expenses = expense_query.order_by(Expense.date.desc()).all()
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

    incomes = (
        Income.query
        .filter(
            Income.user_id == current_user.id,
            func.strftime("%Y-%m", Income.date) == month
        )
        .order_by(Income.date.desc())
        .all()
    )

    total_income = sum(income.amount for income in incomes)
    balance = total_income - float(monthly_total or 0)

    budget = Budget.query.filter_by(
        user_id=current_user.id,
        month=month
    ).first()

    budget_amount = budget.amount if budget else 0
    total_monthly_spending = float(monthly_total or 0)
    budget_remaining = budget_amount - total_monthly_spending

    budget_percentage = (
        min(100, (total_monthly_spending / budget_amount) * 100)
        if budget_amount > 0 else 0
    )

    budget_exceeded = budget_amount > 0 and budget_remaining < 0

    return render_template(
        "dashboard.html",
        expenses=expenses,
        total_spending=total_spending,
        total_income=total_income,
        balance=balance,
        incomes=incomes,
        chart_labels=chart_labels,
        chart_values=chart_values,
        selected_month=month,
        selected_category=category,
        budget=budget,
        budget_amount=budget_amount,
        total_monthly_spending=total_monthly_spending,
        budget_remaining=budget_remaining,
        budget_percentage=budget_percentage,
        budget_exceeded=budget_exceeded,
        start_date=start_date,
        end_date=end_date
    )
