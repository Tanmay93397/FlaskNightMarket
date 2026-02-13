import bcrypt
from nightmarket import app
from flask import render_template, redirect, url_for, flash, request
from nightmarket.models import Item, User
from nightmarket.forms import RegisterForm , LoginForm , PurchaseItemForm, SellItemForm
from nightmarket import db
from flask_login import login_user, logout_user, login_required, current_user

@app.route("/")
@app.route("/home")
def home_page():
    return render_template("home.html")


@app.route("/market", methods=["GET", "POST"])
@login_required
def market_page():

    purchase_form = PurchaseItemForm()
    selling_form = SellItemForm()

    if request.method == "POST":

    # -------- PURCHASE --------
      if purchase_form.submit.data:
        purchased_item = purchase_form.purchased_item.data
        p_item_object = Item.query.filter_by(name=purchased_item).first()

        if p_item_object:
            if current_user.can_purchase(p_item_object):
                current_user.buy(p_item_object)
                flash(f"Purchased {p_item_object.name}!", category="success")
            else:
                flash("Not enough money!", category="danger")

        return redirect(url_for("market_page"))


    # -------- SELL --------
    if selling_form.submit.data:
        sold_item = selling_form.sold_item.data
        s_item_object = Item.query.filter_by(name=sold_item).first()

        if s_item_object and s_item_object.owner == current_user.id:
            current_user.sell(s_item_object)
            flash(f"Sold {s_item_object.name} successfully!", category="success")

        return redirect(url_for("market_page"))


    # ---------------- DISPLAY ----------------
    items = Item.query.filter_by(owner=None).all()
    owned_items = Item.query.filter_by(owner=current_user.id).all()

    return render_template(
        "market.html",
        items=items,
        owned_items=owned_items,
        purchase_form=purchase_form,
        selling_form=selling_form
    )


    






@app.route("/register", methods=['GET', 'POST'])
def register_page():
    form = RegisterForm()

    if form.validate_on_submit():
        user_to_create = User(
            username=form.username.data,
            email=form.email.data,
            password=form.password1.data
        )
        db.session.add(user_to_create)
        db.session.commit()
        login_user(user_to_create)
        flash(f"Account created successfully! You are now logged in as {user_to_create.username}", category="success")
        return redirect(url_for('market_page'))

    if form.errors:
        for err_msg in form.errors.values():
            for err in err_msg:
                flash(err, category="danger")

    return render_template("register.html", form=form)

@app.route('/login', methods=['GET', 'POST'])
def login_page():
    form = LoginForm()

    if form.validate_on_submit():
        attempted_user = User.query.filter_by(
            username=form.username.data
        ).first()

        if attempted_user and bcrypt.check_password_hash(
                attempted_user.password_hash,
                form.password.data
        ):
            login_user(attempted_user)
            flash(f'Success! You are logged in as {attempted_user.username}',
                  category='success')
            return redirect(url_for('market_page'))
        else:
            flash('Username and password do not match! Please try again',
                  category='danger')

    return render_template('login.html', form=form)


@app.route('/logout')
@login_required
def logout_page():
    logout_user()
    flash("You have been logged out.", category="info")
    return redirect(url_for('home_page'))






