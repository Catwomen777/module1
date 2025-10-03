from .schemas import customer_schema, customers_schemas
from flask import request, jsonify
from marshmallow import ValidationError
from sqlalchemy import select
from app.models import customer, db
from . import customers_bp as app
from extensions limiter import limiter, cache


@customer_bp.route('/customers', methods=['POST'])
@limiter.limit("5 per day")
def create_customer():
    data = request.get_json()
    schema = CustomerSchema()
    try:
        customer_data = customer_schema.load(request.json)
    except ValidationError as e:
        return jsonify(e.messages), 400

    query = select(customers).where(customers.email == customer_data['email']) 
    existing_customer = db.session.execute(query).scalars().all()
    if existing_customer:
        return jsonify({"error": "Email already associated with an account."}), 400

    new_customer = customers(**customer_data)
    db.session.add(new_customer)
    db.session.commit()

    return schema.jsonify(new_customer), 201

@customer_bp.route('/customers/<int:customer_id>', methods=['GET'])
@cache.cached(timeout=20)
def get_customers():
    def get_customer():
    query = select(customer)
    members = db.session.execute(query).scalars().all()

    return members_schema.jsonify(members)

@customer_bp.route('/customers/<int:customer_id>', methods=['GET'])
@cache.cached(timeout=30)
def get_customer(customer_id):
    customer = db.session.get(Member, member_id)

    if member:
        return member_schema.jsonify(member), 200
    return jsonify({"error": "Member not found."}), 404

@customer_bp.route('/customers/<int:customer_id>', methods=['PUT'])
@limiter.limit("3 per month")
def update_customer(customer_id):
    customer = db.session.get(customers, customer_id)
    if not customer:
        return jsonify({"error": "Customer not found."}), 404

    data = request.get_json()
    schema = CustomerSchema()
    try:
        customer_data = customer_schema.load(request.json)
    except ValidationError as e:
        return jsonify(e.messages), 400

    for key, value in customer_data.items():
        setattr(customer, key, value)

    db.session.commit()
    return customer_schema.jsonify(customer), 200

@customer_bp.route('/customers/<int:customer_id>', methods=['DELETE'])
@limiter.limit("3 per month")
def delete_customer(customer_id):
    customer = db.session.get(customers, customer_id)
    if not customer:
        return jsonify({"error": "Customer not found."}), 404

    db.session.delete(customer)
    db.session.commit()
    return jsonify({"message": "Customer deleted successfully."}), 200

