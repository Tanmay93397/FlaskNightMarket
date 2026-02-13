from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, SubmitField
from wtforms.validators import Length, EqualTo, Email, DataRequired, ValidationError
from nightmarket.models import User


class RegisterForm(FlaskForm):

    username = StringField('User Name', validators=[Length(min=2, max=30)])
    email = StringField('Email Address', validators=[Email(), DataRequired()])
    password1 = PasswordField('Password', validators=[Length(min=6)])
    password2 = PasswordField('Confirm Password', validators=[EqualTo('password1')])
    submit = SubmitField('Create Account')


    def validate_username(self, username_to_check):
        user = User.query.filter_by(username=username_to_check.data).first()
        if user:
            raise ValidationError('Username already exists! Please try a different username')


    def validate_email(self, email_to_check):
        email = User.query.filter_by(email=email_to_check.data).first()
        if email:
            raise ValidationError('Email Address already exists! Please try a different email')



class LoginForm(FlaskForm):
    username = StringField('User Name', validators=[DataRequired()])
    password = PasswordField('Password', validators=[DataRequired()])
    submit = SubmitField('Sign in')

from wtforms import StringField, SubmitField

class PurchaseItemForm(FlaskForm):
    purchased_item = StringField()
    submit = SubmitField("Purchase Item!")


class SellItemForm(FlaskForm):
    sold_item = StringField()
    submit = SubmitField("Sell Item")
