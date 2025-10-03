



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

class ServiceTicketsSchema(ma.SQLAlchemySchema):
    class Meta:
        model = service_tickets
        load_instance = False
        

    ticket_id = auto_field(dump_only=True)
    customer_id = auto_field(required=True)
    VIN = auto_field(required=True)  # Commented out, as not in model
    issue_description = auto_field(required=True)
    status = auto_field()
    created_at = auto_field(required=True)
    updated_at = auto_field()
    mechanic_id = auto_field()
    total_cost = auto_field()

class MechanicSchema(ma.SQLAlchemySchema):
    class Meta:
        model = mechanics
        load_instance = False
        

    mechanic_id = auto_field(dump_only=True)
    first_name = auto_field(required=True)
    last_name = auto_field(required=True)
    email = auto_field(required=True)
    phone = auto_field()
    # address = auto_field()  # Commented out, as not in model
    specialization = auto_field()

class InventorySchema(ma.SQLAlchemySchema):
    class Meta:
        model = inventory
        load_instance = False
        unknown = EXCLUDE

    inventory_id = auto_field(dump_only=True)
    name = auto_field(required=True)
    price = auto_field(required=True)
    
    include_fk = True
    
customer_schema = CustomerSchema()
customers_schema = CustomerSchema(many=True)

service_tickets_schema = ProductSchema()
service_tickets_schema = ProductSchema(many=True)

mechanics_schema = OrdersSchema(many=True)
mechanics_schema = OrdersSchema()

inventory_schema = InventorySchema()
inventories_schema = InventorySchema(many=True)