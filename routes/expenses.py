from datetime import date

from flask import Blueprint, render_template, redirect, url_for, flash, request
from flask_login import login_required, current_user

from models import db
from models.expense import Expense

expenses_bp = Blueprint("expenses", __name__)


@expenses_bp.route("/add", methods=["GET", "POST"])
@login_required
def add_expense():
    today = date.today().isoformat()

    if request.method == "POST":
        title = request.form.get("title", "").strip()
        amount_text = request.form.get("amount", "").strip()
        category = request.form.get("category", "").strip()
        expense_date = request.form.get("date", "").strip()
        description = request.form.get("description", "").strip()

        try:
            amount = float(amount_text)
            parsed_date = date.fromisoformat(expense_date)

            if not title or not category or amount <= 0:
                raise ValueError

        except (ValueError, TypeError):
            flash("Enter valid expense details and an amount greater than zero.", "danger")
            return render_template("add_expense.html", today=today)

        expense = Expense(
            title=title,
            amount=amount,
            category=category,
            date=parsed_date,
            description=description,
            user_id=current_user.id
        )

        db.session.add(expense)
        db.session.commit()

        flash("Expense added successfully.", "success")
        return redirect(url_for("dashboard.index"))

    return render_template("add_expense.html", today=today)


@expenses_bp.route("/edit/<int:expense_id>", methods=["GET", "POST"])
@login_required
def edit_expense(expense_id):
    expense = Expense.query.filter_by(
        id=expense_id,
        user_id=current_user.id
    ).first_or_404()

    if request.method == "POST":
        title = request.form.get("title", "").strip()
        amount_text = request.form.get("amount", "").strip()
        category = request.form.get("category", "").strip()
        expense_date = request.form.get("date", "").strip()
        description = request.form.get("description", "").strip()

        try:
            amount = float(amount_text)
            parsed_date = date.fromisoformat(expense_date)

            if not title or not category or amount <= 0:
                raise ValueError

        except (ValueError, TypeError):
            flash("Enter valid expense details and an amount greater than zero.", "danger")
            return render_template("edit_expense.html", expense=expense)

        expense.title = title
        expense.amount = amount
        expense.category = category
        expense.date = parsed_date
        expense.description = description

        db.session.commit()

        flash("Expense updated successfully.", "success")
        return redirect(url_for("dashboard.index"))

    return render_template("edit_expense.html", expense=expense)


@expenses_bp.route("/delete/<int:expense_id>", methods=["POST"])
@login_required
def delete_expense(expense_id):
    expense = Expense.query.filter_by(
        id=expense_id,
        user_id=current_user.id
    ).first_or_404()

    db.session.delete(expense)
    db.session.commit()

    flash("Expense deleted successfully.", "success")
    return redirect(url_for("dashboard.index"))