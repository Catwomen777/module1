from flask import Flask, request, jsonify
from flask_sqlalchemy import SQLAlchemy
from flask_marshmallow import Marshmallow
from sqlalchemy.orm import DeclarativeBase, relationship, mapped_column, Mapped
from typing import List
from sqlalchemy import Integer, String, Float, Date, ForeignKey, Table
from marshmallow import ValidationError, EXCLUDE
from sqlalchemy import select
from marshmallow_sqlalchemy import SQLAlchemyAutoSchema, auto_field

app = Flask(__name__)

app.config['SQLALCHEMY_DATABASE_URI'] = 'mysql+pymysql://root:Cats7@localhost/Mecshop'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

class Base(DeclarativeBase):
    pass

db = SQLAlchemy(app, model_class=Base)
ma = Marshmallow(app)
metadata = Base.metadata



class customers(Base):
    __tablename__ = 'customers'
    customer_id: Mapped[int] = mapped_column(Integer, primary_key=True)
    first_name: Mapped[str] = mapped_column(String(50), nullable=False)
    last_name: Mapped[str] = mapped_column(String(50), nullable=False)
    email: Mapped[str] = mapped_column(String(100), unique=True, nullable=False)
    phone: Mapped[str] = mapped_column(String(15), nullable=True)
    address: Mapped[str] = mapped_column(String(200), nullable=True)
    city: Mapped[str] = mapped_column(String(50), nullable=True)
    state: Mapped[str] = mapped_column(String(50), nullable=True)
    zip_code: Mapped[str] = mapped_column(String(10), nullable=True)
    country: Mapped[str] = mapped_column(String(50), nullable=True)
    service_tickets: Mapped[List["service_tickets"]] = relationship("service_tickets",back_populates="customers")  
    
class service_tickets(Base):
    __tablename__ = 'service_tickets'
    ticket_id: Mapped[int] = mapped_column(Integer, primary_key=True)
    customer_id: Mapped[int] = mapped_column(ForeignKey('customers.customer_id'), nullable=False)
    issue_description: Mapped[str] = mapped_column(String(500), nullable=False)
    product_id: Mapped[int] = mapped_column(ForeignKey('inventory.inventory_id'), nullable=False)
    status: Mapped[str] = mapped_column(String(20), nullable=False, default='Open')
    created_at: Mapped[Date] = mapped_column(Date, nullable=False)
    updated_at: Mapped[Date] = mapped_column(Date, nullable=True)
    mechanic_id: Mapped[int] = mapped_column(ForeignKey('mechanics.mechanic_id'), nullable=True)
    total_cost: Mapped[float] = mapped_column(Float, nullable=True)
    customers: Mapped[List["customers"]] = relationship("customers",back_populates="service_tickets")
    mechanics: Mapped[List["mechanics"]] = relationship("mechanics",back_populates="service_tickets")
    product: Mapped[List["product_inventory"]] = relationship("product_inventory",back_populates="service_tickets")
      

class mechanics(Base):
    __tablename__ = 'mechanics'
    mechanic_id: Mapped[int] = mapped_column(Integer, primary_key=True)
    first_name: Mapped[str] = mapped_column(String(50), nullable=False)
    last_name: Mapped[str] = mapped_column(String(50), nullable=False)
    email: Mapped[str] = mapped_column(String(100), unique=True, nullable=False)
    phone: Mapped[str] = mapped_column(String(15), nullable=True)
    specialization: Mapped[str] = mapped_column(String(100), nullable=True)
    service_tickets: Mapped[List["service_tickets"]] = relationship("service_tickets",back_populates="mechanics")  
    
class product_inventory(Base):
    __tablename__ = 'products_inventory'
    inventory_id: Mapped[int] = mapped_column(Integer, primary_key=True)
    product: Mapped[str] = mapped_column(String(100), nullable=False)
    price: Mapped[float] = mapped_column(Float, nullable=False)
    service_tickets: Mapped[List["service_tickets"]] = relationship("service_tickets",back_populates="product")

class CustomerSchema(ma.SQLAlchemySchema):
    class Meta:
        model = customers
        load_instance = False
        
    customer_id = auto_field(dump_only=True)
    first_name = auto_field(required=True)
    last_name = auto_field(required=True)
    email = auto_field(required=True)
    phone = auto_field()
    address = auto_field()

class ServiceTicketSchema(ma.SQLAlchemySchema):
    class Meta:
        model = service_tickets
        load_instance = True
       

    ticket_id = auto_field(dump_only=True)
    customer_id = auto_field(required=True)
    VIN = auto_field(required=True) 
    issue_description = auto_field(required=True)
    status = auto_field()
    created_at = auto_field(required=True)
    updated_at = auto_field()
    mechanic_id = auto_field()
    total_cost = auto_field()

class MechanicSchema(ma.SQLAlchemySchema):
    class Meta:
        model = mechanics
        load_instance = True
        unknown = EXCLUDE

    mechanic_id = auto_field(dump_only=True)
    first_name = auto_field(required=True)
    last_name = auto_field(required=True)
    email = auto_field(required=True)
    phone = auto_field()
    # address = auto_field()  # Commented out, as not in model
    specialization = auto_field()

class ProductsInventorySchema(ma.SQLAlchemySchema):
    class Meta:
        model = inventory
        load_instance = True
        unknown = EXCLUDE

    inventory_id = auto_field(dump_only=True)
    name = auto_field(required=True)
    price = auto_field(required=True)
    
         
@app.route('/customers', methods=['POST'])
def create_customer():
    data = request.get_json()
    schema = CustomerSchema()
    try:
        customer_data = customer_schema.load(request.json)
    except ValidationError as e:
        return jsonify(err.messages), 400
    
    query = select(Customer).where(Customer.email == member_data['email']) 
    existing_customer = db.session.execute(query).scalars().all()
    if existing_member:
        return jsonify({"error": "Email already associated with an account."}), 400
    
    
    new_customer = customers(**customer_data)
    db.session.add(new_customer)
    db.session.commit()
    
    return schema.jsonify(new_customer), 201
        
customer_schema = CustomerSchema()
customers_schema = CustomerSchema(many=True)

service_tickets_schema = ProductSchema()
service_tickets_schema = ProductSchema(many=True)

mechanics_schema = OrdersSchema(many=True)
mechanis_schema = OrdersSchema()

inventory_schema = InventorySchema()
inventory_schema = InventorySchema(many=True)

@app.route('/customers', methods=['POST'])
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

@app.route('/customers/<int:customer_id>', methods=['GET'])
def get_customers():
    query = select(customer)
    members = db.session.execute(query).scalars().all()

    return members_schema.jsonify(members)

@app.route('/customers/<int:customer_id>', methods=['GET'])
def get_customer(customer_id):
    customer = db.session.get(Member, member_id)

    if member:
        return member_schema.jsonify(member), 200
    return jsonify({"error": "Member not found."}), 404

@app.route('/customers/<int:customer_id>', methods=['PUT'])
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

@app.route('/customers/<int:customer_id>', methods=['DELETE'])
def delete_customer(customer_id):
    customer = db.session.get(customers, customer_id)
    if not customer:
        return jsonify({"error": "Customer not found."}), 404

    db.session.delete(customer)
    db.session.commit()
    return jsonify({"message": "Customer deleted successfully."}), 200

@app.route('/service_tickets', methods=['POST'])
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

@app.route('/service_tickets', methods=['GET'])
def get_service_tickets():
    query = select(service_tickets)
    tickets = db.session.execute(query).scalars().all()
    return tickets_schema.jsonify(tickets)
    tickets = db.session.execute(query).scalars().all()
    return tickets_schema.jsonify(tickets)

@app.route('/service_tickets/<int:ticket_id>', methods=['GET'])
def get_service_ticket(ticket_id):      
    ticket = db.session.get(service_tickets, ticket_id)
    if ticket:
        return ticket_schema.jsonify(ticket), 200
    return jsonify({"error": "Service ticket not found."}), 404

@app.route('/ticket_id/assign-mechanic/<mechanic-id>', methods=['PUT'])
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

app.route('/ticket_id/remove-mechanic/<mechanic-id>', methods=['PUT'])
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

@app.route('/service_tickets/<int:ticket_id>', methods=['PUT'])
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

@app.route('/service_tickets/<int:ticket_id>', methods=['DELETE'])
def delete_service_ticket(ticket_id):
    ticket = db.session.get(service_tickets, ticket_id)
    if not ticket:
        return jsonify({"error": "Service ticket not found."}), 404

    db.session.delete(ticket)
    db.session.commit()
    return jsonify({"message": "Service ticket deleted successfully."}), 200

@app.route('/mechanics', methods=['POST'])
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

@app.route('/mechanics', methods=['GET'])
def get_mechanics():
    query = select(mechanics)
    mechanics_list = db.session.execute(query).scalars().all()
    return mechanics_schema.jsonify(mechanics_list)
    mechanics_list = db.session.execute(query).scalars().all()
    return mechanics_schema.jsonify(mechanics_list)

@app.route('/mechanics/<int:mechanic_id>', methods=['GET'])
def get_mechanic(mechanic_id):
    mechanic = db.session.get(mechanics, mechanic_id)
    if mechanic:
        return mechanic_schema.jsonify(mechanic), 200
    return jsonify({"error": "Mechanic not found."}), 404

@app.route('/mechanics/<int:mechanic_id>', methods=['PUT'])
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

@app.route('/mechanics/<int:mechanic_id>', methods=['DELETE'])
def delete_mechanic(mechanic_id):
    mechanic = db.session.get(mechanics, mechanic_id)
    if not mechanic:
        return jsonify({"error": "Mechanic not found."}), 404

    db.session.delete(mechanic)
    db.session.commit()
    return jsonify({"message": "Mechanic deleted successfully."}), 200

@app.route('/inventory', methods=['POST'])
def create_inventory_item():
    data = request.get_json()
    schema = InventorySchema()
    try:
        item_data = inventory_schema.load(request.json)
    except ValidationError as e:
        return jsonify(e.messages), 400

    new_item = inventory(**item_data)
    db.session.add(new_item)
    db.session.commit()

    return schema.jsonify(new_item), 201

@app.route('/inventory', methods=['GET'])
def get_inventory_items():
    query = select(inventory)
    items = db.session.execute(query).scalars().all()
    return items_schema.jsonify(items)
    items = db.session.execute(query).scalars().all()
    return items_schema.jsonify(items)

@app.route('/inventory/<int:item_id>', methods=['GET'])
def get_inventory_item(item_id):
    item = db.session.get(inventory, item_id)
    if item:
        return inventory_schema.jsonify(item), 200
    return jsonify({"error": "Inventory item not found."}), 404

@app.route('/inventory/<int:item_id>', methods=['PUT'])
def update_inventory_item(item_id):
    item = db.session.get(inventory, item_id)
    if not item:
        return jsonify({"error": "Inventory item not found."}), 404

    data = request.get_json()
    schema = InventorySchema()
    try:
        item_data = inventory_schema.load(request.json)
    except ValidationError as e:
        return jsonify(e.messages), 400

    for key, value in item_data.items():
        setattr(item, key, value)

    db.session.commit()
    return inventory_schema.jsonify(item), 200

@app.route('/inventory/<int:item_id>', methods=['DELETE'])
def delete_inventory_item(item_id):
    item = db.session.get(inventory, item_id)
    if not item:
        return jsonify({"error": "Inventory item not found."}), 404

    db.session.delete(item)
    db.session.commit()
    return jsonify({"message": "Inventory item deleted successfully."}), 200

if __name__ == '__main__':
    app.run(debug=True)
    
    
    
