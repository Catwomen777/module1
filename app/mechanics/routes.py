from .schemas import mechanic_schema, mechanics_schemas
from flask import request, jsonify
from marshmallow import ValidationError
from sqlalchemy import select
from app.models import customer, db
from . import customers_bp as app
from .schemas import mechanic_schema, mechanics_schema
from app.models import mechanics

@mechanic_bp.route('/mechanics', methods=['POST'])
@limiter.limit("5 per day")
def create_mechanic():  
    data = request.get_json()
    schema = MechanicSchema()
    try:
        mechanic_data = mechanic_schema.load(request.json)
    except ValidationError as e:
        return jsonify(e.messages), 400

    query = select(mechanics).where(mechanics.email == mechanic_data['email']) 
    existing_mechanic = db.session.execute(query).scalars().all()
    if existing_mechanic:
        return jsonify({"error": "Email already associated with an account."}), 400

    new_mechanic = mechanics(**mechanic_data)
    db.session.add(new_mechanic)
    db.session.commit()

    return schema.jsonify(new_mechanic), 201

@mechanic_bp.route('/mechanics', methods=['GET'])
@limiter.limit("20 per day")
def get_mechanics():
    query = select(mechanics)
    mechanics_list = db.session.execute(query).scalars().all()
    return mechanics_schema.jsonify(mechanics_list)
    mechanics_list = db.session.execute(query).scalars().all()
    return mechanics_schema.jsonify(mechanics_list)

@mechanic_bp.route('/mechanics/<int:mechanic_id>', methods=['GET'])
def get_mechanic(mechanic_id):
cache.cached(timeout=60)
    mechanic = db.session.get(mechanics, mechanic_id)
    if mechanic:
        return mechanic_schema.jsonify(mechanic), 200
    return jsonify({"error": "Mechanic not found."}), 404

@mechanic_bp.route('/mechanics/<int:mechanic_id>', methods=['PUT'])
def update_mechanic(mechanic_id):
    mechanic = db.session.get(mechanics, mechanic_id)
    if not mechanic:
        return jsonify({"error": "Mechanic not found."}), 404

    data = request.get_json()
    schema = MechanicSchema()
    try:
        mechanic_data = mechanic_schema.load(request.json)
    except ValidationError as e:
        return jsonify(e.messages), 400

    for key, value in mechanic_data.items():
        setattr(mechanic, key, value)

    db.session.commit()
    return mechanic_schema.jsonify(mechanic), 200

@mechanic_bp.route('/mechanics/<int:mechanic_id>', methods=['DELETE'])
@limiter.limit("20 per day")
def delete_mechanic(mechanic_id):
    mechanic = db.session.get(mechanics, mechanic_id)
    if not mechanic:
        return jsonify({"error": "Mechanic not found."}), 404

    db.session.delete(mechanic)
    db.session.commit()
    return jsonify({"message": "Mechanic deleted successfully."}), 200
