from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, EmailField, SubmitField,BooleanField , IntegerField
from wtforms.fields.choices import SelectField
from wtforms.fields.numeric import FloatField, DecimalField
from wtforms.validators import DataRequired, Length, EqualTo, Email, length, NumberRange
from flask_wtf.file import FileField, FileRequired

class SignUpForm(FlaskForm):
    email = EmailField('Email', validators=[DataRequired(), Email()])
    username = StringField('Username', validators=[DataRequired(), Length(min=2)])
    password1 = PasswordField('Enter your Password', validators=[DataRequired(), Length(min=6)])
    password2 = PasswordField('Confirm Your Password',validators=[DataRequired(), Length(min=6)])
    submit = SubmitField('Sign Up')


class LoginForm(FlaskForm):
    email = EmailField('Email', validators=[DataRequired(), Email()])
    password = PasswordField('Enter your Password', validators=[DataRequired(), length(min=6)])
    submit = SubmitField('Log in')

class PasswordChangeForm(FlaskForm):
    current_password = PasswordField('Current Password', validators=[DataRequired(),length(min=6)])
    new_password = PasswordField('New Password', validators=[DataRequired(), length(min=6)])
    confirm_new_password = PasswordField('Confirm New Password', validators=[DataRequired(), length(min=6)])
    change_password = SubmitField('Change Password')


class ShopItemsForm(FlaskForm):
    product_name = StringField('Name of Product' , validators=[DataRequired()])
    product_price = DecimalField('Price', validators=[DataRequired(), NumberRange(min=0)])
    previous_price = FloatField('Previous Price',validators=[DataRequired()])
    in_stock = IntegerField('In Stock ', validators=[DataRequired(), NumberRange(min= 0)])
    product_picture = FileField ('Product Picture' , validators=[DataRequired()])
    flash_sale = BooleanField('Flash Sale')

    add_product = SubmitField('Add Product')
    update_product = SubmitField('Update')


class OrderForm(FlaskForm):
    order_status = SelectField('Order Status', choices=[('Pending','Pending'),('Accepted','Accepted'),
                                                        ('Out for delivery','Out for delivery'),
                                                        ('Delivered','Delivered'),('Canceled','Canceled')])
    update = SubmitField('Update Status')