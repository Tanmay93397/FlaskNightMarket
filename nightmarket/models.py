from nightmarket import db, login_manager
from nightmarket import bcrypt
from flask_login import UserMixin


@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

class User(db.Model, UserMixin):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(30), nullable=False, unique=True)
    email = db.Column(db.String(50), nullable=False, unique=True)
    password_hash = db.Column(db.String(60), nullable=False)
    budget = db.Column(db.Integer, nullable=False, default=1500)
    items = db.relationship('Item', backref='owned_user', lazy=True)

    @property
    def prettier_budget(self):
        if len(str(self.budget)) >= 4:
            return f"${str(self.budget)[:-3]},{str(self.budget)[-3:]}"
        else:
            return f"${self.budget}"

    @property
    def password(self):
     raise AttributeError("Password is not readable!")


    @password.setter
    def password(self, plain_text_password):
        self.password_hash = bcrypt.generate_password_hash(
            plain_text_password
        ).decode('utf-8')

    def check_password_correction(self, attempted_password):
        return bcrypt.check_password_hash(
            self.password_hash,
            attempted_password
        )

    #  ADD THESE
    def can_purchase(self, item_obj):
     return self.budget >= item_obj.price

    def buy(self, item_obj):
     self.budget -= item_obj.price
     item_obj.owner = self.id
     db.session.commit()

    def sell(self, item_obj):
     self.budget += item_obj.price 
     item_obj.owner = None
     db.session.commit()




class Item(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(30), nullable=False, unique=True)
    barcode = db.Column(db.String(12), nullable=False, unique=True)
    price = db.Column(db.Integer, nullable=False)
    description = db.Column(db.String(1024), nullable=False, unique=True)
    owner = db.Column(db.Integer, db.ForeignKey('user.id'))

    def __repr__(self):
        return f"Item {self.name}"
