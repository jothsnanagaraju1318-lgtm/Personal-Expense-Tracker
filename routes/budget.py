
from datetime import date

from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_required, current_user

from models import db
from models.budget import Budget

budget_bp = Blueprint("budget", __name__)


@budget_bp.route("/budget", methods=["GET", "POST"])
@login_required
def manage_budget():
    current_month = date.today().strftime("%Y-%m")

    if request.method == "POST":
        month = request.form.get("month", "").strip()
        amount_text = request.form.get("amount", "").strip()

        try:
            date.fromisoformat(month + "-01")
            amount = float(amount_text)

            if amount <= 0:
                raise ValueError

        except (ValueError, TypeError):
            flash("Please enter a valid month and budget amount.", "danger")
            return redirect(url_for("budget.manage_budget"))

        budget = Budget.query.filter_by(
            user_id=current_user.id,
            month=month
        ).first()

        if budget:
            budget.amount = amount
            flash("Monthly budget updated successfully.", "success")
        else:
            budget = Budget(
                month=month,
                amount=amount,
                user_id=current_user.id
            )
            db.session.add(budget)
            flash("Monthly budget saved successfully.", "success")

        db.session.commit()
        return redirect(url_for("dashboard.index", month=month))

    return render_template(
        "budget.html",
        current_month=current_month
    )
