from flask import Flask
from flask_security import Security, utils

from flask_restful import Api
from flask_cors import CORS

from controllers.database import db
from controllers.config import Config
from controllers.user_datastore import user_datastore
from controllers.models import *


def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    db.init_app(app)
    security = Security(app, user_datastore)

    api = Api(app, prefix='/api')

    with app.app_context():
        db.create_all()

        admin_role = user_datastore.find_or_create_role(
            name='admin',
            description='Administrator'
        )

        owner_role = user_datastore.find_or_create_role(
            name='equipment_owner',
            description='Equipment Owner'
        )

        customer_role = user_datastore.find_or_create_role(
            name='customer',
            description='Customer'
        )

        if not user_datastore.find_user(email='admin@gmail.com'):
            user_datastore.create_user(
                email='admin@gmail.com',
                password=utils.hash_password('adminhello'),
                roles=[admin_role]
            )

        db.session.commit()

    return app, api


app, api = create_app()

CORS(app)


from controllers.authentication_api import (
    LoginAPI,
    LogoutAPI,
    RegisterAPI,
    CheckEmailAPI,
    AdminStatsAPI,
    EquipmentOwnerMeAPI,
    CustomerMeAPI
)

api.add_resource(LoginAPI, '/login')
api.add_resource(LogoutAPI, '/logout')
api.add_resource(RegisterAPI, '/register')
api.add_resource(CheckEmailAPI, '/check_email')

api.add_resource(AdminStatsAPI, '/admin/stats')

api.add_resource(
    EquipmentOwnerMeAPI,
    '/equipment_owner/me'
)

api.add_resource(
    CustomerMeAPI,
    '/customer/me'
)


from controllers.crud_apis import (
    EquipmentOwnerAPI,
    CustomerAPI,
    EquipmentAPI,
    RentalRequestAPI
)

api.add_resource(
    EquipmentOwnerAPI,
    '/equipment_owners',
    '/equipment_owners/<int:owner_id>'
)

api.add_resource(
    CustomerAPI,
    '/customers',
    '/customers/<int:customer_id>'
)

api.add_resource(
    EquipmentAPI,
    '/equipment',
    '/equipment/<int:equipment_id>'
)

api.add_resource(
    RentalRequestAPI,
    '/rental_requests',
    '/rental_requests/<int:rental_request_id>'
)


if __name__ == '__main__':
    app.run(debug=True)