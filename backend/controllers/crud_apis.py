from flask_restful import Resource
from datetime import datetime
from flask import request, jsonify, make_response
from flask_security import auth_token_required, current_user, roles_accepted

from controllers.database import db
from controllers.models import *


# CRUD APIs for Equipment
class EquipmentAPI(Resource):

    @auth_token_required
    def get(self, equipment_id=None):

        if equipment_id:
            equipment = Equipment.query.get(equipment_id)

            if not equipment:
                return make_response(jsonify({
                    "message": "Equipment not found."
                }), 404)

            if current_user.has_role("equipment_owner"):
                if not current_user.equipment_owner:
                    return make_response(jsonify({
                        "message": "Equipment Owner profile not found."
                    }), 404)

                if equipment.equipment_owner_id != current_user.equipment_owner.id:
                    return make_response(jsonify({
                        "message": "Unauthorized"
                    }), 403)

            equipment_data = {
                "id": equipment.id,
                "name": equipment.name,
                "category": equipment.category,
                "description": equipment.description,
                "price_per_day": equipment.price_per_day,
                "location": equipment.location,
                "pincode": equipment.pincode,
                "availability_status": equipment.availability_status,
                "equipment_owner_id": equipment.equipment_owner_id,
                "equipment_owner_name": equipment.equipment_owner.name if equipment.equipment_owner else None
            }

            return make_response(jsonify(equipment_data), 200)

        if current_user.has_role("equipment_owner"):

            if not current_user.equipment_owner:
                return make_response(jsonify({
                    "message": "Equipment Owner profile not found."
                }), 404)

            equipments = Equipment.query.filter_by(
                equipment_owner_id=current_user.equipment_owner.id
            ).all()

        else:
            equipments = Equipment.query.all()

        equipments_data = []

        for equipment in equipments:
            equipments_data.append({
                "id": equipment.id,
                "name": equipment.name,
                "category": equipment.category,
                "description": equipment.description,
                "price_per_day": equipment.price_per_day,
                "location": equipment.location,
                "pincode": equipment.pincode,
                "availability_status": equipment.availability_status,
                "equipment_owner_id": equipment.equipment_owner_id,
                "equipment_owner_name": equipment.equipment_owner.name if equipment.equipment_owner else None
            })

        return make_response(jsonify(equipments_data), 200)

    @auth_token_required
    @roles_accepted("equipment_owner")
    def post(self):

        owner = current_user.equipment_owner

        if not owner:
            return make_response(jsonify({
                "message": "Equipment Owner not found."
            }), 404)

        if not owner.user.active:
            return make_response(jsonify({
                "message": "Equipment Owner is blocked."
            }), 403)

        if owner.verification_status != "Approved":
            return make_response(jsonify({
                "message": "Equipment Owner is not verified yet."
            }), 403)

        data = request.get_json()

        if not data:
            return make_response(jsonify({
                "message": "Request body is required."
            }), 400)

        new_equipment = Equipment(
            name=data.get("name"),
            category=data.get("category"),
            description=data.get("description"),
            price_per_day=data.get("price_per_day"),
            location=data.get("location"),
            pincode=data.get("pincode"),
            availability_status=data.get("availability_status", True),
            equipment_owner_id=owner.id
        )

        db.session.add(new_equipment)
        db.session.commit()

        return make_response(jsonify({
            "message": "Equipment created successfully.",
            "id": new_equipment.id
        }), 201)

    @auth_token_required
    @roles_accepted("equipment_owner", "admin")
    def put(self, equipment_id):

        equipment = Equipment.query.get(equipment_id)

        if not equipment:
            return make_response(jsonify({
                "message": "Equipment not found."
            }), 404)

        owner = current_user.equipment_owner

        if current_user.has_role("equipment_owner"):

            if not owner:
                return make_response(jsonify({
                    "message": "Equipment Owner not found."
                }), 404)

            if equipment.equipment_owner_id != owner.id:
                return make_response(jsonify({
                    "message": "Unauthorized"
                }), 403)

        data = request.get_json()

        if not data:
            return make_response(jsonify({
                "message": "Request body is required."
            }), 400)

        equipment.name = data.get("name", equipment.name)
        equipment.category = data.get("category", equipment.category)
        equipment.description = data.get("description", equipment.description)
        equipment.price_per_day = data.get("price_per_day", equipment.price_per_day)
        equipment.location = data.get("location", equipment.location)
        equipment.pincode = data.get("pincode", equipment.pincode)
        equipment.availability_status = data.get(
            "availability_status",
            equipment.availability_status
        )

        db.session.commit()

        return make_response(jsonify({
            "message": "Equipment updated successfully.",
            "equipment": {
                "id": equipment.id,
                "name": equipment.name,
                "category": equipment.category,
                "description": equipment.description,
                "price_per_day": equipment.price_per_day,
                "location": equipment.location,
                "pincode": equipment.pincode,
                "availability_status": equipment.availability_status,
                "equipment_owner_id": equipment.equipment_owner_id
            }
        }), 200)

    @auth_token_required
    @roles_accepted("admin", "equipment_owner")
    def delete(self, equipment_id):

        equipment = Equipment.query.get(equipment_id)

        if not equipment:
            return make_response(jsonify({
                "message": "Equipment not found."
            }), 404)

        owner = current_user.equipment_owner

        if current_user.has_role("equipment_owner"):

            if not owner:
                return make_response(jsonify({
                    "message": "Equipment Owner not found."
                }), 404)

            if equipment.equipment_owner_id != owner.id:
                return make_response(jsonify({
                    "message": "Unauthorized"
                }), 403)

        RentalRequest.query.filter_by(equipment_id=equipment.id).delete()

        db.session.delete(equipment)
        db.session.commit()

        return make_response(jsonify({
            "message": "Equipment deleted successfully."
        }), 200)

# CRUD APIs for Equipment Owners
class EquipmentOwnerAPI(Resource):

    @auth_token_required
    def get(self, owner_id=None):

        if owner_id:
            owner = EquipmentOwner.query.get(owner_id)

            if not owner:
                return make_response(jsonify({
                    "message": "Equipment Owner not found."
                }), 404)

            owner_data = {
                "id": owner.id,
                "name": owner.name,
                "phone": owner.phone,
                "address": owner.address,
                "pincode": owner.pincode,
                "description": owner.description,
                "date_created": owner.date_created.isoformat() if owner.date_created else None,
                "verification_status": owner.verification_status,
                "user_id": owner.user_id,
                "active_status": owner.user.active
            }

            return make_response(jsonify(owner_data), 200)

        owners = EquipmentOwner.query.all()

        owners_data = []

        for owner in owners:
            owners_data.append({
                "id": owner.id,
                "name": owner.name,
                "phone": owner.phone,
                "address": owner.address,
                "pincode": owner.pincode,
                "description": owner.description,
                "date_created": owner.date_created.isoformat() if owner.date_created else None,
                "verification_status": owner.verification_status,
                "user_id": owner.user_id,
                "active_status": owner.user.active
            })

        return make_response(jsonify(owners_data), 200)

    @auth_token_required
    @roles_accepted("equipment_owner")
    def post(self):

        data = request.get_json()

        if not data:
            return make_response(jsonify({
                "message": "Request body is required."
            }), 400)

        new_owner = EquipmentOwner(
            name=data.get("name"),
            phone=data.get("phone"),
            address=data.get("address"),
            pincode=data.get("pincode"),
            description=data.get("description"),
            date_created=datetime.utcnow(),
            verification_status="Pending",
            user_id=current_user.id
        )

        db.session.add(new_owner)
        db.session.commit()

        return make_response(jsonify({
            "message": "Equipment Owner profile created successfully.",
            "owner_id": new_owner.id
        }), 201)

    @auth_token_required
    @roles_accepted("equipment_owner", "admin")
    def put(self, owner_id):

        owner = EquipmentOwner.query.get(owner_id)

        if not owner:
            return make_response(jsonify({
                "message": "Equipment Owner not found."
            }), 404)

        data = request.get_json()

        if not data:
            return make_response(jsonify({
                "message": "Request body is required."
            }), 400)

        # Admin rejects owner registration
        if data.get("verification_status") == "Rejected":

            user = owner.user

            db.session.delete(owner)
            db.session.delete(user)
            db.session.commit()

            return make_response(jsonify({
                "message": "Equipment Owner rejected and removed from the system."
            }), 200)

        owner.name = data.get("name", owner.name)
        owner.phone = data.get("phone", owner.phone)
        owner.address = data.get("address", owner.address)
        owner.pincode = data.get("pincode", owner.pincode)
        owner.description = data.get("description", owner.description)
        owner.verification_status = data.get(
            "verification_status",
            owner.verification_status
        )

        owner.user.active = data.get(
            "active_status",
            owner.user.active
        )

        db.session.commit()

        return make_response(jsonify({
            "message": "Equipment Owner updated successfully.",
            "equipment_owner": {
                "id": owner.id,
                "name": owner.name,
                "phone": owner.phone,
                "address": owner.address,
                "pincode": owner.pincode,
                "description": owner.description,
                "verification_status": owner.verification_status,
                "active_status": owner.user.active
            }
        }), 200)

    @auth_token_required
    @roles_accepted("equipment_owner", "admin")
    def delete(self, owner_id):

        owner = EquipmentOwner.query.get(owner_id)

        if not owner:
            return make_response(jsonify({
                "message": "Equipment Owner not found."
            }), 404)

        user = owner.user

        equipments = Equipment.query.filter_by(
            equipment_owner_id=owner.id
        ).all()

        for equipment in equipments:
            RentalRequest.query.filter_by(
                equipment_id=equipment.id
            ).delete()

        Equipment.query.filter_by(
            equipment_owner_id=owner.id
        ).delete()

        db.session.delete(owner)
        db.session.delete(user)

        db.session.commit()

        return make_response(jsonify({
            "message": "Equipment Owner deleted successfully."
        }), 200)    
    
# CRUD APIs for Customers
class CustomerAPI(Resource):

    @auth_token_required
    def get(self, customer_id=None):

        if customer_id:
            customer = Customer.query.get(customer_id)

            if not customer:
                result = {
                    'message': 'Customer not found.'
                }
                return make_response(jsonify(result), 404)

            customer_data = {
                'id': customer.id,
                'name': customer.name,
                'phone': customer.phone,
                'address': customer.address,
                'pincode': customer.pincode,
                'user_id': customer.user_id,
                'active_status': customer.user.active
            }

            return make_response(jsonify(customer_data), 200)

        customers = Customer.query.all()
        customers_data = []

        for customer in customers:
            customers_data.append({
                'id': customer.id,
                'name': customer.name,
                'phone': customer.phone,
                'address': customer.address,
                'pincode': customer.pincode,
                'user_id': customer.user_id,
                'active_status': customer.user.active
            })

        return make_response(jsonify(customers_data), 200)

    @auth_token_required
    @roles_accepted('customer')
    def post(self):

        data = request.get_json()

        if not data:
            result = {
                'message': 'Request body is required.'
            }
            return make_response(jsonify(result), 400)

        name = data.get('name', '')
        phone = data.get('phone', '')
        address = data.get('address', '')
        pincode = data.get('pincode', '')

        new_customer = Customer(
            name=name,
            phone=phone,
            address=address,
            pincode=pincode,
            user_id=current_user.id
        )

        db.session.add(new_customer)
        db.session.commit()

        result = {
            'message': 'Customer profile created successfully.',
            'id': new_customer.id
        }

        return make_response(jsonify(result), 201)

    @auth_token_required
    @roles_accepted('customer', 'admin')
    def put(self, customer_id):

        customer = Customer.query.get(customer_id)

        if not customer:
            return make_response(jsonify({
                'message': 'Customer not found.'
            }), 404)

        data = request.get_json()

        if not data:
            return make_response(jsonify({
                'message': 'Request body is required.'
            }), 400)

        customer.name = data.get('name', customer.name)
        customer.phone = data.get('phone', customer.phone)
        customer.address = data.get('address', customer.address)
        customer.pincode = data.get('pincode', customer.pincode)
        customer.user.active = data.get('active_status', customer.user.active)

        db.session.commit()

        result = {
            'message': 'Customer updated successfully.',
            'customer': {
                'id': customer.id,
                'name': customer.name,
                'phone': customer.phone,
                'address': customer.address,
                'pincode': customer.pincode,
                'user_id': customer.user_id,
                'active_status': customer.user.active
            }
        }

        return make_response(jsonify(result), 200)

    @auth_token_required
    @roles_accepted('customer', 'admin')
    def delete(self, customer_id):

        customer = Customer.query.get(customer_id)

        if not customer:
            result = {
                'message': 'Customer not found.'
            }
            return make_response(jsonify(result), 404)

        RentalRequest.query.filter_by(customer_id=customer.id).delete()

        db.session.delete(customer)
        db.session.commit()

        result = {
            'message': 'Customer deleted successfully.'
        }

        return make_response(jsonify(result), 200)    

# CRUD APIs for Rental Requests
class RentalRequestAPI(Resource):

    @auth_token_required
    def get(self, rental_request_id=None):

        if rental_request_id:

            rental_request = RentalRequest.query.get(rental_request_id)

            if not rental_request:
                return make_response(jsonify({
                    'message': 'Rental Request not found.'
                }), 404)

            rental_data = {
                'id': rental_request.id,
                'request_date': rental_request.request_date.isoformat() if rental_request.request_date else None,
                'start_date': rental_request.start_date.isoformat() if rental_request.start_date else None,
                'end_date': rental_request.end_date.isoformat() if rental_request.end_date else None,
                'return_date': rental_request.return_date.isoformat() if rental_request.return_date else None,
                'rental_status': rental_request.rental_status,
                'remarks': rental_request.remarks,
                'review': rental_request.review,
                'rating': rental_request.rating,

                'customer': {
                    'id': rental_request.customer.id,
                    'name': rental_request.customer.name,
                    'phone': rental_request.customer.phone,
                    'address': rental_request.customer.address,
                    'pincode': rental_request.customer.pincode,
                    'user_id': rental_request.customer.user_id
                },

                'equipment': {
                    'id': rental_request.equipment.id,
                    'name': rental_request.equipment.name,
                    'category': rental_request.equipment.category,
                    'description': rental_request.equipment.description,
                    'price_per_day': rental_request.equipment.price_per_day,
                    'location': rental_request.equipment.location,
                    'pincode': rental_request.equipment.pincode,
                    'availability_status': rental_request.equipment.availability_status,
                    'equipment_owner_id': rental_request.equipment.equipment_owner_id,
                    'equipment_owner_name': rental_request.equipment.equipment_owner.name
                    if rental_request.equipment.equipment_owner else None
                }
            }

            return make_response(jsonify(rental_data), 200)

        else:

            if current_user.has_role('customer'):

                if not current_user.customer:
                    return make_response(jsonify([]), 200)

                rental_requests = RentalRequest.query.filter_by(
                    customer_id=current_user.customer.id
                ).all()

            elif current_user.has_role('equipment_owner'):

                owner = current_user.equipment_owner

                if not owner:
                    return make_response(jsonify({
                        "message": "Equipment Owner profile not found."
                    }), 404)

                rental_requests = []

                for equipment in owner.equipment_details:
                    rental_requests.extend(equipment.rental_request_details)

            else:
                rental_requests = RentalRequest.query.all()

            rental_requests_data = []

            for rental_request in rental_requests:

                rental_requests_data.append({
                    'id': rental_request.id,
                    'request_date': rental_request.request_date.isoformat() if rental_request.request_date else None,
                    'start_date': rental_request.start_date.isoformat() if rental_request.start_date else None,
                    'end_date': rental_request.end_date.isoformat() if rental_request.end_date else None,
                    'return_date': rental_request.return_date.isoformat() if rental_request.return_date else None,
                    'rental_status': rental_request.rental_status,
                    'remarks': rental_request.remarks,
                    'review': rental_request.review,
                    'rating': rental_request.rating,

                    'customer': {
                        'id': rental_request.customer.id,
                        'name': rental_request.customer.name,
                        'phone': rental_request.customer.phone,
                        'address': rental_request.customer.address,
                        'pincode': rental_request.customer.pincode,
                        'user_id': rental_request.customer.user_id
                    },

                    'equipment': {
                        'id': rental_request.equipment.id,
                        'name': rental_request.equipment.name,
                        'category': rental_request.equipment.category,
                        'description': rental_request.equipment.description,
                        'price_per_day': rental_request.equipment.price_per_day,
                        'location': rental_request.equipment.location,
                        'pincode': rental_request.equipment.pincode,
                        'availability_status': rental_request.equipment.availability_status,
                        'equipment_owner_id': rental_request.equipment.equipment_owner_id,
                        'equipment_owner_name': rental_request.equipment.equipment_owner.name
                        if rental_request.equipment.equipment_owner else None
                    }
                })

            return make_response(jsonify(rental_requests_data), 200)

    @auth_token_required
    @roles_accepted('customer')
    def post(self):

        data = request.get_json()

        if not data:
            return make_response(jsonify({
                'message': 'Request body is required.'
            }), 400)

        customer = current_user.customer

        if not customer:
            return make_response(jsonify({
                'message': 'Customer not found.'
            }), 404)

        equipment_id = data.get('equipment_id')

        if not equipment_id:
            return make_response(jsonify({
                'message': 'Equipment ID is required.'
            }), 400)

        equipment = Equipment.query.get(equipment_id)

        if not equipment:
            return make_response(jsonify({
                'message': 'Equipment not found.'
            }), 404)

        existing = RentalRequest.query.filter_by(
            customer_id=customer.id,
            equipment_id=equipment.id
        ).first()

        if existing:
            return make_response(jsonify({
                'message': 'Rental request already exists for this equipment.'
            }), 400)

        start_date = datetime.strptime(
            data.get('start_date'),
            "%Y-%m-%d"
        ).date()

        end_date = datetime.strptime(
            data.get('end_date'),
            "%Y-%m-%d"
        ).date()

        new_request = RentalRequest(
            equipment_id=equipment.id,
            customer_id=customer.id,
            start_date=start_date,
            end_date=end_date,
            request_date=datetime.utcnow(),
            rental_status="Requested"
        )

        db.session.add(new_request)
        db.session.commit()

        return make_response(jsonify({
            'message': 'Rental Request created successfully.',
            'rental_request': {
                'id': new_request.id,
                'equipment_id': new_request.equipment_id,
                'customer_id': new_request.customer_id,
                'status': new_request.rental_status
            }
        }), 201)

    @auth_token_required
    @roles_accepted('equipment_owner')
    def put(self, rental_request_id):

        rental_request = RentalRequest.query.get(rental_request_id)

        if not rental_request:
            return make_response(jsonify({
                "message": "Rental Request not found."
            }), 404)

        if rental_request.equipment.equipment_owner_id != current_user.equipment_owner.id:
            return make_response(jsonify({
                "message": "Unauthorized"
            }), 403)

        if not current_user.active:
            return make_response(jsonify({
                "message": "Equipment Owner is blocked."
            }), 403)

        data = request.get_json()

        if not data:
            return make_response(jsonify({
                'message': 'Request body is required.'
            }), 400)

        rental_request.rental_status = data.get(
            'rental_status',
            rental_request.rental_status
        )

        rental_request.return_date = (
            datetime.strptime(data.get('return_date'), "%Y-%m-%d").date()
            if data.get('return_date')
            else rental_request.return_date
        )

        rental_request.remarks = data.get(
            'remarks',
            rental_request.remarks
        )

        rental_request.review = data.get(
            'review',
            rental_request.review
        )

        rental_request.rating = data.get(
            'rating',
            rental_request.rating
        )

        db.session.commit()

        return make_response(jsonify({
            'message': 'Rental Request updated successfully.',
            'rental_request': {
                'id': rental_request.id,
                'status': rental_request.rental_status,
                'return_date': rental_request.return_date.isoformat()
                if rental_request.return_date else None
            }
        }), 200)

    @auth_token_required
    @roles_accepted('customer')
    def delete(self, rental_request_id):

        rental_request = RentalRequest.query.get(rental_request_id)

        if not rental_request:
            return make_response(jsonify({
                'message': 'Rental Request not found.'
            }), 404)

        if rental_request.customer_id != current_user.customer.id:
            return make_response(jsonify({
                'message': 'Unauthorized'
            }), 403)

        db.session.delete(rental_request)
        db.session.commit()

        return make_response(jsonify({
            'message': 'Rental Request deleted successfully.'
        }), 200)
