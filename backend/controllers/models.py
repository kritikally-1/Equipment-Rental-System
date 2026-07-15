from controllers.database import db
from flask_security import UserMixin, RoleMixin


class User(db.Model, UserMixin):
    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    email = db.Column(db.String(255), unique=True, nullable=False)
    password = db.Column(db.String(255), nullable=False)
    active = db.Column(db.Boolean(), default=True)

    fs_uniquifier = db.Column(db.String(255), unique=True, nullable=False)
    fs_token_uniquifier = db.Column(db.String(255), unique=True, nullable=False)

    roles = db.relationship('Role', secondary='user_roles')

    equipment_owner = db.relationship(
        'EquipmentOwner',
        backref='user',
        uselist=False
    )

    customer = db.relationship(
        'Customer',
        backref='user',
        uselist=False
    )


class Role(db.Model, RoleMixin):
    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    name = db.Column(db.String(80), unique=True)
    description = db.Column(db.String(255))


class UserRoles(db.Model):
    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'))
    role_id = db.Column(db.Integer, db.ForeignKey('role.id'))


class EquipmentOwner(db.Model):
    id = db.Column(db.Integer, primary_key=True, autoincrement=True)

    name = db.Column(db.String(255), nullable=False)
    phone = db.Column(db.String(20))
    address = db.Column(db.String(255))
    pincode = db.Column(db.String(10))
    description = db.Column(db.String(500))
    date_created = db.Column(db.Date)
    verification_status = db.Column(
        db.String(50),
        default="Pending"
    )

    user_id = db.Column(
        db.Integer,
        db.ForeignKey('user.id'),
        nullable=False
    )

    equipment_details = db.relationship(
        'Equipment',
        backref='equipment_owner',
        lazy=True,
        cascade="all, delete-orphan"
    )


class Customer(db.Model):
    id = db.Column(db.Integer, primary_key=True, autoincrement=True)

    name = db.Column(db.String(255), nullable=False)
    phone = db.Column(db.String(20))
    address = db.Column(db.String(255))
    pincode = db.Column(db.String(10))

    user_id = db.Column(
        db.Integer,
        db.ForeignKey('user.id'),
        nullable=False
    )

    rental_request_details = db.relationship(
        'RentalRequest',
        backref='customer',
        lazy=True,
        cascade="all, delete-orphan"
    )


class Equipment(db.Model):
    id = db.Column(db.Integer, primary_key=True, autoincrement=True)

    name = db.Column(db.String(255), nullable=False)
    category = db.Column(db.String(255))
    description = db.Column(db.String(500))

    price_per_day = db.Column(db.Float)

    location = db.Column(db.String(255))
    pincode = db.Column(db.String(10))

    availability_status = db.Column(
        db.Boolean,
        default=True
    )

    equipment_owner_id = db.Column(
        db.Integer,
        db.ForeignKey('equipment_owner.id'),
        nullable=False
    )

    rental_request_details = db.relationship(
        'RentalRequest',
        backref='equipment',
        lazy=True,
        cascade="all, delete-orphan"
    )


class RentalRequest(db.Model):
    id = db.Column(db.Integer, primary_key=True, autoincrement=True)

    equipment_id = db.Column(
        db.Integer,
        db.ForeignKey('equipment.id'),
        nullable=False
    )

    customer_id = db.Column(
        db.Integer,
        db.ForeignKey('customer.id'),
        nullable=False
    )

    start_date = db.Column(db.Date)
    end_date = db.Column(db.Date)
    request_date = db.Column(db.Date)
    return_date = db.Column(db.Date)

    rental_status = db.Column(
        db.String(50),
        default="Requested"
    )

    remarks = db.Column(db.String(500))
    review = db.Column(db.String(500))
    rating = db.Column(db.Integer)

    __table_args__ = (
        db.UniqueConstraint(
            'equipment_id',
            'customer_id',
            name='unique_rental_request'
        ),
    )