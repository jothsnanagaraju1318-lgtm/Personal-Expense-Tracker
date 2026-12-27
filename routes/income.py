
from datetime import date

from flask import Blueprint, render_template, redirect, url_for, flash, request
from flask_login import login_required, current_user

from models import db
from models.income import Income

income_bp = Blueprint("income", __name__)


@income_bp.route("/income/add", methods=["GET", "POST"])
@login_required
def add_income():
    today = date.today().isoformat()

    if request.method == "POST":
        title = request.form.get("title", "").strip()
        amount_text = request.form.get("amount", "").strip()
        source = request.form.get("source", "").strip()
        income_date = request.form.get("date", "").strip()
        description = request.form.get("description", "").strip()

        try:
            amount = float(amount_text)
            parsed_date = date.fromisoformat(income_date)

            if not title or not source or amount <= 0:
                raise ValueError

        except (ValueError, TypeError):
            flash("Please enter valid income details.", "danger")
            return render_template("add_income.html", today=today)

        income = Income(
            title=title,
            amount=amount,
            source=source,
            date=parsed_date,
            description=description,
            user_id=current_user.id
        )

        db.session.add(income)
        db.session.commit()

        flash("Income added successfully.", "success")
        return redirect(url_for("dashboard.index"))

    return render_template("add_income.html", today=today)


@income_bp.route("/income/edit/<int:income_id>", methods=["GET", "POST"])
@login_required
def edit_income(income_id):
    income = Income.query.filter_by(
        id=income_id,
        user_id=current_user.id
    ).first_or_404()

    if request.method == "POST":
        title = request.form.get("title", "").strip()
        amount_text = request.form.get("amount", "").strip()
        source = request.form.get("source", "").strip()
        income_date = request.form.get("date", "").strip()
        description = request.form.get("description", "").strip()

        try:
            amount = float(amount_text)
            parsed_date = date.fromisoformat(income_date)

            if not title or not source or amount <= 0:
                raise ValueError

        except (ValueError, TypeError):
            flash("Please enter valid income details.", "danger")
            return render_template("edit_income.html", income=income)

        income.title = title
        income.amount = amount
        income.source = source
        income.date = parsed_date
        income.description = description

        db.session.commit()

        flash("Income updated successfully.", "success")
        return redirect(url_for("dashboard.index"))

    return render_template("edit_income.html", income=income)


@income_bp.route("/income/delete/<int:income_id>", methods=["POST"])
@login_required
def delete_income(income_id):
    income = Income.query.filter_by(
        id=income_id,
        user_id=current_user.id
    ).first_or_404()

    db.session.delete(income)
    db.session.commit()

    flash("Income deleted successfully.", "success")
    return redirect(url_for("dashboard.index"))
