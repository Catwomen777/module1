from flask_sqlalchemy import SQLAlchemy
from flask_marshmallow import Marshmallow
from sqlalchemy.orm import DeclarativeBase, relationship, mapped_column, Mapped
from typing import List
from sqlalchemy import Integer, String, Float, Date, ForeignKey
from . import app  # Assuming 'app' is defined in the __init__.py of

class Base(DeclarativeBase):
    pass

db = SQLAlchemy(app, model_class=Base)

db.init_app(app)

Service_tickets = db.Table(
    'service_tickets',
    Base.metadata,
    db.Column('ticket_id', db.ForeignKey('service_tickets')), 
    db.Column('customer_id', db.ForeignKey('.customer_id')),
    db.Column('product_id', db.ForeignKey('products.product_id')),
    db.Column('mechanic_id', db.ForeignKey('mechanics.mechanic_id'))
    )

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
    orders: Mapped[List["orders"]] = relationship(back_populates="customer")  # Commented out, as "orders" is undefined

class service_tickets(Base):
    __tablename__ = 'service_tickets'
    ticket_id: Mapped[int] = mapped_column(Integer, primary_key=True)
    customer_id: Mapped[int] = mapped_column(ForeignKey('customers.customer_id'), nullable=False)
    product_id: Mapped[int] = mapped_column(ForeignKey('products.product_id'), nullable=False)  # Commented out, as "products" is undefined
    issue_description: Mapped[str] = mapped_column(String(500), nullable=False)
    status: Mapped[str] = mapped_column(String(20), nullable=False, default='Open')
    created_at: Mapped[Date] = mapped_column(Date, nullable=False)
    updated_at: Mapped[Date] = mapped_column(Date, nullable=True)
    mechanic_id: Mapped[int] = mapped_column(ForeignKey('mechanics.mechanic_id'), nullable=True)
    total_cost: Mapped[float] = mapped_column(Float, nullable=True)
    customer: Mapped["customers"] = relationship(back_populates="service_tickets")  # Commented out, as back_populates not defined
    products: Mapped["products"] = relationship(back_populates="service_tickets")   # Commented out, as "products" is undefined

class mechanics(Base):
    __tablename__ = 'mechanics'
    mechanic_id: Mapped[int] = mapped_column(Integer, primary_key=True)
    first_name: Mapped[str] = mapped_column(String(50), nullable=False)
    last_name: Mapped[str] = mapped_column(String(50), nullable=False)
    email: Mapped[str] = mapped_column(String(100), unique=True, nullable=False)
    phone: Mapped[str] = mapped_column(String(15), nullable=True)
    specialization: Mapped[str] = mapped_column(String(100), nullable=True)
    service_tickets: Mapped[List["service_tickets"]] = relationship(back_populates="mechanic")  # Commented out, as back_populates not defined

class inventory(Base):
    __tablename__ = 'inventory'
    inventory_id: Mapped[int] = mapped_column(Integer, primary_key=True)
    name: Mapped[str] = mapped_column(String(100), nullable=False)
    price: Mapped[float] = mapped_column(Float, nullable=False)
