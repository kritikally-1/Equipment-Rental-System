from flask_restful import Resource
from flask import request, jsonify, make_response
from flask_security import (
    utils,
    auth_token_required,
    roles_accepted,
    current_user
)

from controllers.user_datastore import user_datastore
from controllers.database import db
from controllers.models import *


class CheckEmailAPI(Resource):
    def post(self):
        credentials = request.get_json()

        if not credentials:
            return make_response(jsonify({
                "message": "Credentials are required."
            }), 400)

        email = credentials.get("email")

        if not email:
            return make_response(jsonify({
                "message": "Email is required."
            }), 400)

        user = user_datastore.find_user(email=email)

        return make_response(jsonify({
            "available": user is None
        }), 200)


class LoginAPI(Resource):
    def post(self):

        login_credentials = request.get_json()

        if not login_credentials:
            return make_response(jsonify({
                "message": "Login credentials are required."
            }), 400)

        email = login_credentials.get("email")
        password = login_credentials.get("password")

        if not email or not password:
            return make_response(jsonify({
                "message": "Email and password are required."
            }), 400)

        user = user_datastore.find_user(email=email)

        if not user:
            return make_response(jsonify({
                "message": "User not found."
            }), 404)

        if not utils.verify_password(password, user.password):
            return make_response(jsonify({
                "message": "Invalid password."
            }), 401)

        utils.login_user(user)
        auth_token = user.get_auth_token()

        response = {
            "message": "Login successful.",
            "user_details": {
                "email": user.email,
                "auth_token": auth_token,
                "roles": [role.name for role in user.roles]
            }
        }

        return make_response(jsonify(response), 200)


class LogoutAPI(Resource):

    @auth_token_required
    def post(self):

        utils.logout_user()

        return make_response(jsonify({
            "message": "Logout Successful."
        }), 200)


class RegisterAPI(Resource):
    def post(self):

        creds = request.get_json()

        if not creds:
            return make_response(jsonify({
                "message": "Registration credentials are required."
            }), 400)

        email = creds.get("email")
        password = creds.get("password")
        role = creds.get("role")

        if not email or not password or not role:
            return make_response(jsonify({
                "message": "Email, password and role are required."
            }), 400)

        if role not in ["equipment_owner", "customer"]:
            return make_response(jsonify({
                "message": "Invalid role."
            }), 400)

        if user_datastore.find_user(email=email):
            return make_response(jsonify({
                "message": "User with this email already exists."
            }), 409)

        user_role = user_datastore.find_role(role)

        if not user_role:
            return make_response(jsonify({
                "message": "Role does not exist."
            }), 400)

        user_datastore.create_user(
            email=email,
            password=utils.hash_password(password),
            roles=[user_role]
        )

        db.session.commit()

        return make_response(jsonify({
            "message": "User registered successfully.",
            "user_details": {
                "email": email,
                "roles": [user_role.name]
            }
        }), 201)


class AdminStatsAPI(Resource):

    @auth_token_required
    @roles_accepted("admin")
    def get(self):

        total_equipment_owners = EquipmentOwner.query.count()
        total_customers = Customer.query.count()
        total_equipment = Equipment.query.count()
        total_rental_requests = RentalRequest.query.count()

        result = {
            "total_equipment_owners": total_equipment_owners,
            "total_customers": total_customers,
            "total_equipment": total_equipment,
            "total_rental_requests": total_rental_requests,
            "role": current_user.roles[0].name if current_user.roles else None
        }

        return make_response(jsonify(result), 200)


class EquipmentOwnerMeAPI(Resource):

    @auth_token_required
    @roles_accepted("equipment_owner")
    def get(self):

        owner = current_user.equipment_owner

        if not owner:
            return make_response(jsonify({
                "exists": False
            }), 200)

        owner_data = {
            "exists": True,
            "equipment_owner": {
                "id": owner.id,
                "name": owner.name,
                "phone": owner.phone,
                "address": owner.address,
                "pincode": owner.pincode,
                "description": owner.description,
                "verification_status": owner.verification_status,
                "user_id": owner.user_id
            }
        }

        return make_response(jsonify(owner_data), 200)


class CustomerMeAPI(Resource):

    @auth_token_required
    @roles_accepted("customer")
    def get(self):

        customer = current_user.customer

        if not customer:
            return make_response(jsonify({
                "exists": False
            }), 200)

        customer_data = {
            "exists": True,
            "customer": {
                "id": customer.id,
                "name": customer.name,
                "phone": customer.phone,
                "address": customer.address,
                "pincode": customer.pincode,
                "user_id": customer.user_id
            }
        }

        return make_response(jsonify(customer_data), 200)