from . schemas import service_tickets_schema, service_tickets_schemas
from flask import request, jsonify
from marshmallow import ValidationError
from sqlalchemy import select
from app.models import customer, db
from . import customers_bp as app
from .schemas import service_ticket_schema, tickets_schema
from app.models import service_tickets, mechanics
from limiters import limiter, cache


@service_ticket_bp.route('/service_tickets', methods=['POST'])
@limiter.limit("20 per hour")
def create_service_ticket():
    data = request.get_json()
    schema = serviceTicketSchema()
    try:
        ticket_data = service_ticket_schema.load(request.json)
    except ValidationError as e:
        return jsonify(e.messages), 400

    new_ticket = service_tickets(**ticket_data)
    db.session.add(new_ticket)
    db.session.commit()

    return schema.jsonify(new_ticket), 201

@service_ticket_bp.route('/service_tickets', methods=['GET'])
@cache.cached(timeout=60)
def get_service_tickets():
    query = select(service_tickets)
    tickets = db.session.execute(query).scalars().all()
    return tickets_schema.jsonify(tickets)
    tickets = db.session.execute(query).scalars().all()
    return tickets_schema.jsonify(tickets)

@service_ticket_bp.route('/service_tickets/<int:ticket_id>', methods=['GET'])
def get_service_ticket(ticket_id):      
    ticket = db.session.get(service_tickets, ticket_id)
    if ticket:
        return ticket_schema.jsonify(ticket), 200
    return jsonify({"error": "Service ticket not found."}), 404

@service_ticket_bp.route('/ticket_id/assign-mechanic/<mechanic-id>', methods=['PUT'])
@cache.cached(timeout=60)
def assign_mechanic(ticket_id, mechanic_id):
    ticket = db.session.get(service_tickets, ticket_id)
    if not ticket:
        return jsonify({"error": "Service ticket not found."}), 404

    mechanic = db.session.get(mechanics, mechanic_id)
    if not mechanic:
        return jsonify({"error": "Mechanic not found."}), 404

    ticket.mechanic_id = mechanic_id
    db.session.commit()
    return ticket_schema.jsonify(ticket), 200

@service_ticket_bp.route('/ticket_id/remove-mechanic/<mechanic-id>', methods=['PUT'])
@cache.cached(timeout=60)
def remove_mechanic(ticket_id, mechanic_id):
    ticket = db.session.get(service_tickets, ticket_id)
    if not ticket:
        return jsonify({"error": "Service ticket not found."}), 404

    mechanic = db.session.get(mechanics, mechanic_id)
    if not mechanic:
        return jsonify({"error": "Mechanic not found."}), 404

    if ticket.mechanic_id != mechanic_id:
        return jsonify({"error": "This mechanic is not assigned to the ticket."}), 400

    ticket.mechanic_id = None
    db.session.commit()
    return ticket_schema.jsonify(ticket), 200

@service_ticket_bp.route('/service_tickets/<int:ticket_id>', methods=['PUT'])
@limiter.limit("30 per hour")
def update_service_ticket(ticket_id):   
    ticket = db.session.get(service_tickets, ticket_id)
    if not ticket:
        return jsonify({"error": "Service ticket not found."}), 404

    data = request.get_json()
    schema = serviceTicketSchema()
    try:
        ticket_data = service_ticket_schema.load(request.json)
    except ValidationError as e:
        return jsonify(e.messages), 400

    for key, value in ticket_data.items():
        setattr(ticket, key, value)

    db.session.commit()
    return ticket_schema.jsonify(ticket), 200

@sevice_ticket_bp.route('/service_tickets/<int:ticket_id>', methods=['DELETE'])
@limiter.limit("30 per day")
def delete_service_ticket(ticket_id):
    ticket = db.session.get(service_tickets, ticket_id)
    if not ticket:
        return jsonify({"error": "Service ticket not found."}), 404

    db.session.delete(ticket)
    db.session.commit()
    return jsonify({"message": "Service ticket deleted successfully."}), 200