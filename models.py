from sqlalchemy.ext.declarative import as_declarative, declared_attr
from sqlalchemy.orm import class_mapper
import uuid
from datetime import datetime
from decimal import Decimal

from sqlalchemy import Column, Integer, String, Boolean, DateTime, Time, Float, Text, ForeignKey, JSON, Numeric, Date, \
    TIMESTAMP, UUID, LargeBinary, text, Interval
from sqlalchemy.types import Enum
from sqlalchemy.ext.declarative import declarative_base


@as_declarative()
class Base:
    id: int
    __name__: str

    # Auto-generate table name if not provided
    @declared_attr
    def __tablename__(cls):
        return cls.__name__.lower()

    # Generic to_dict() method
    def to_dict(self):
        """
        Converts the SQLAlchemy model instance to a dictionary, ensuring UUID fields are converted to strings.
        """
        result = {}
        for column in class_mapper(self.__class__).columns:
            value = getattr(self, column.key)
                # Handle UUID fields
            if isinstance(value, uuid.UUID):
                value = str(value)
            # Handle datetime fields
            elif isinstance(value, datetime):
                value = value.isoformat()  # Convert to ISO 8601 string
            # Handle Decimal fields
            elif isinstance(value, Decimal):
                value = float(value)

            result[column.key] = value
        return result




class Users(Base):
    __tablename__ = 'users'
    id = Column(Integer, primary_key=True, autoincrement=True )
    role = Column(String, primary_key=False )
    first_name = Column(String, primary_key=False )
    last_name = Column(String, primary_key=False )
    email = Column(String, primary_key=False )
    phone_number = Column(String, primary_key=False )
    password_hash = Column(String, primary_key=False )
    avatar_url = Column(String, primary_key=False )
    status = Column(String, primary_key=False )
    is_verified = Column(Integer, primary_key=False )
    last_login_at = Column(String, primary_key=False )
    created_at = Column(String, primary_key=False )
    updated_at = Column(String, primary_key=False )
    is_deleted = Column(Integer, primary_key=False )


class Addresses(Base):
    __tablename__ = 'addresses'
    id = Column(Integer, primary_key=True, autoincrement=True )
    user_id = Column(Integer, primary_key=False )
    restaurant_id = Column(Integer, primary_key=False )
    address_line_1 = Column(String, primary_key=False )
    address_line_2 = Column(String, primary_key=False )
    city = Column(String, primary_key=False )
    state = Column(String, primary_key=False )
    postal_code = Column(String, primary_key=False )
    latitude = Column(Float, primary_key=False )
    longitude = Column(Float, primary_key=False )
    address_type = Column(String, primary_key=False )
    is_default = Column(Integer, primary_key=False )
    created_at = Column(String, primary_key=False )
    updated_at = Column(String, primary_key=False )
    is_deleted = Column(Integer, primary_key=False )


class Restaurants(Base):
    __tablename__ = 'restaurants'
    id = Column(Integer, primary_key=True, autoincrement=True )
    owner_user_id = Column(Integer, primary_key=False )
    name = Column(String, primary_key=False )
    description = Column(String, primary_key=False )
    cuisine_type = Column(String, primary_key=False )
    rating = Column(Float, primary_key=False )
    review_count = Column(Integer, primary_key=False )
    min_order_value = Column(Float, primary_key=False )
    delivery_fee = Column(Float, primary_key=False )
    estimated_delivery_time = Column(Integer, primary_key=False )
    is_open = Column(Integer, primary_key=False )
    status = Column(String, primary_key=False )
    logo_url = Column(String, primary_key=False )
    banner_url = Column(String, primary_key=False )
    created_at = Column(String, primary_key=False )
    updated_at = Column(String, primary_key=False )
    is_deleted = Column(Integer, primary_key=False )


class Menus(Base):
    __tablename__ = 'menus'
    id = Column(Integer, primary_key=True, autoincrement=True )
    restaurant_id = Column(Integer, primary_key=False )
    name = Column(String, primary_key=False )
    description = Column(String, primary_key=False )
    is_active = Column(Integer, primary_key=False )
    sort_order = Column(Integer, primary_key=False )
    created_at = Column(String, primary_key=False )
    updated_at = Column(String, primary_key=False )
    is_deleted = Column(Integer, primary_key=False )


class MenuItems(Base):
    __tablename__ = 'menu_items'
    id = Column(Integer, primary_key=True, autoincrement=True )
    restaurant_id = Column(Integer, primary_key=False )
    menu_id = Column(Integer, primary_key=False )
    name = Column(String, primary_key=False )
    description = Column(String, primary_key=False )
    price = Column(Float, primary_key=False )
    is_vegetarian = Column(Integer, primary_key=False )
    is_available = Column(Integer, primary_key=False )
    image_url = Column(String, primary_key=False )
    calories = Column(Integer, primary_key=False )
    rating = Column(Float, primary_key=False )
    review_count = Column(Integer, primary_key=False )
    created_at = Column(String, primary_key=False )
    updated_at = Column(String, primary_key=False )
    is_deleted = Column(Integer, primary_key=False )


class Orders(Base):
    __tablename__ = 'orders'
    id = Column(Integer, primary_key=True, autoincrement=True )
    customer_user_id = Column(Integer, primary_key=False )
    restaurant_id = Column(Integer, primary_key=False )
    delivery_agent_user_id = Column(Integer, primary_key=False )
    delivery_address_id = Column(Integer, primary_key=False )
    order_number = Column(String, primary_key=False )
    status = Column(String, primary_key=False )
    total_amount = Column(Float, primary_key=False )
    subtotal = Column(Float, primary_key=False )
    delivery_fee = Column(Float, primary_key=False )
    tax_amount = Column(Float, primary_key=False )
    discount_amount = Column(Float, primary_key=False )
    payment_method = Column(String, primary_key=False )
    payment_status = Column(String, primary_key=False )
    placed_at = Column(String, primary_key=False )
    confirmed_at = Column(String, primary_key=False )
    delivered_at = Column(String, primary_key=False )
    estimated_delivery_time = Column(String, primary_key=False )
    notes = Column(String, primary_key=False )
    created_at = Column(String, primary_key=False )
    updated_at = Column(String, primary_key=False )
    is_deleted = Column(Integer, primary_key=False )


class OrderItems(Base):
    __tablename__ = 'order_items'
    id = Column(Integer, primary_key=True, autoincrement=True )
    order_id = Column(Integer, primary_key=False )
    menu_item_id = Column(Integer, primary_key=False )
    quantity = Column(Integer, primary_key=False )
    unit_price = Column(Float, primary_key=False )
    subtotal = Column(Float, primary_key=False )
    notes = Column(String, primary_key=False )
    created_at = Column(String, primary_key=False )
    updated_at = Column(String, primary_key=False )


class RatingsReviews(Base):
    __tablename__ = 'ratings_reviews'
    id = Column(Integer, primary_key=True, autoincrement=True )
    user_id = Column(Integer, primary_key=False )
    order_id = Column(Integer, primary_key=False )
    restaurant_id = Column(Integer, primary_key=False )
    rating = Column(Integer, primary_key=False )
    review_text = Column(String, primary_key=False )
    review_type = Column(String, primary_key=False )
    is_approved = Column(Integer, primary_key=False )
    response_text = Column(String, primary_key=False )
    created_at = Column(String, primary_key=False )
    updated_at = Column(String, primary_key=False )
    is_deleted = Column(Integer, primary_key=False )


