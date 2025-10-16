from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException
import models, schemas
import boto3
import jwt
import datetime
import requests
import math
import random
import asyncio
from pathlib import Path


async def get_restaurants(db: Session):

    query = db.query(models.Restaurants)

    restaurants_all = query.all()
    restaurants_all = (
        [new_data.to_dict() for new_data in restaurants_all]
        if restaurants_all
        else restaurants_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"restaurants_all": restaurants_all},
    }
    return res


async def get_menu_items(db: Session):

    query = db.query(models.MenuItems)

    menu_items_all = query.all()
    menu_items_all = (
        [new_data.to_dict() for new_data in menu_items_all]
        if menu_items_all
        else menu_items_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"menu_items_all": menu_items_all},
    }
    return res


async def get_addresses(db: Session):

    query = db.query(models.Addresses)

    addresses_all = query.all()
    addresses_all = (
        [new_data.to_dict() for new_data in addresses_all]
        if addresses_all
        else addresses_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"addresses_all": addresses_all},
    }
    return res


async def post_addresses(db: Session, raw_data: schemas.PostAddresses):
    user_id: int = raw_data.user_id
    restaurant_id: int = raw_data.restaurant_id
    address_line_1: str = raw_data.address_line_1
    address_line_2: str = raw_data.address_line_2
    city: str = raw_data.city
    state: str = raw_data.state
    postal_code: str = raw_data.postal_code
    latitude: float = raw_data.latitude
    longitude: float = raw_data.longitude
    address_type: str = raw_data.address_type
    is_default: int = raw_data.is_default
    created_at: str = raw_data.created_at
    updated_at: str = raw_data.updated_at
    is_deleted: int = raw_data.is_deleted

    record_to_be_added = {
        "city": city,
        "state": state,
        "user_id": user_id,
        "latitude": latitude,
        "longitude": longitude,
        "created_at": created_at,
        "is_default": is_default,
        "is_deleted": is_deleted,
        "updated_at": updated_at,
        "postal_code": postal_code,
        "address_type": address_type,
        "restaurant_id": restaurant_id,
        "address_line_1": address_line_1,
        "address_line_2": address_line_2,
    }
    new_addresses = models.Addresses(**record_to_be_added)
    db.add(new_addresses)
    db.commit()
    db.refresh(new_addresses)
    addresses_inserted_record = new_addresses.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"addresses_inserted_record": addresses_inserted_record},
    }
    return res


async def delete_addresses_id(db: Session, id: int):

    query = db.query(models.Addresses)
    query = query.filter(and_(models.Addresses.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        addresses_deleted = record_to_delete.to_dict()
    else:
        addresses_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"addresses_deleted": addresses_deleted},
    }
    return res


async def get_menus(db: Session):

    query = db.query(models.Menus)

    menus_all = query.all()
    menus_all = (
        [new_data.to_dict() for new_data in menus_all] if menus_all else menus_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"menus_all": menus_all},
    }
    return res


async def post_menus(db: Session, raw_data: schemas.PostMenus):
    restaurant_id: int = raw_data.restaurant_id
    name: str = raw_data.name
    description: str = raw_data.description
    is_active: int = raw_data.is_active
    sort_order: int = raw_data.sort_order
    created_at: str = raw_data.created_at
    updated_at: str = raw_data.updated_at
    is_deleted: int = raw_data.is_deleted

    record_to_be_added = {
        "name": name,
        "is_active": is_active,
        "created_at": created_at,
        "is_deleted": is_deleted,
        "sort_order": sort_order,
        "updated_at": updated_at,
        "description": description,
        "restaurant_id": restaurant_id,
    }
    new_menus = models.Menus(**record_to_be_added)
    db.add(new_menus)
    db.commit()
    db.refresh(new_menus)
    menus_inserted_record = new_menus.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"menus_inserted_record": menus_inserted_record},
    }
    return res


async def put_menus_id(db: Session, raw_data: schemas.PutMenusId):
    id: int = raw_data.id
    restaurant_id: int = raw_data.restaurant_id
    name: str = raw_data.name
    description: str = raw_data.description
    is_active: int = raw_data.is_active
    sort_order: int = raw_data.sort_order
    created_at: str = raw_data.created_at
    updated_at: str = raw_data.updated_at
    is_deleted: int = raw_data.is_deleted

    query = db.query(models.Menus)
    query = query.filter(and_(models.Menus.id == id))
    menus_edited_record = query.first()

    if menus_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "is_active": is_active,
            "created_at": created_at,
            "is_deleted": is_deleted,
            "sort_order": sort_order,
            "updated_at": updated_at,
            "description": description,
            "restaurant_id": restaurant_id,
        }.items():
            setattr(menus_edited_record, key, value)

        db.commit()
        db.refresh(menus_edited_record)

        menus_edited_record = (
            menus_edited_record.to_dict()
            if hasattr(menus_edited_record, "to_dict")
            else vars(menus_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"menus_edited_record": menus_edited_record},
    }
    return res


async def delete_menus_id(db: Session, id: int):

    query = db.query(models.Menus)
    query = query.filter(and_(models.Menus.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        menus_deleted = record_to_delete.to_dict()
    else:
        menus_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"menus_deleted": menus_deleted},
    }
    return res


async def get_users(db: Session):

    query = db.query(models.Users)

    users_all = query.all()
    users_all = (
        [new_data.to_dict() for new_data in users_all] if users_all else users_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_all": users_all},
    }
    return res


async def post_users(db: Session, raw_data: schemas.PostUsers):
    role: str = raw_data.role
    first_name: str = raw_data.first_name
    last_name: str = raw_data.last_name
    email: str = raw_data.email
    phone_number: str = raw_data.phone_number
    password_hash: str = raw_data.password_hash
    avatar_url: str = raw_data.avatar_url
    status: str = raw_data.status
    is_verified: int = raw_data.is_verified
    last_login_at: str = raw_data.last_login_at
    created_at: str = raw_data.created_at
    updated_at: str = raw_data.updated_at
    is_deleted: int = raw_data.is_deleted

    record_to_be_added = {
        "role": role,
        "email": email,
        "status": status,
        "last_name": last_name,
        "avatar_url": avatar_url,
        "created_at": created_at,
        "first_name": first_name,
        "is_deleted": is_deleted,
        "updated_at": updated_at,
        "is_verified": is_verified,
        "phone_number": phone_number,
        "last_login_at": last_login_at,
        "password_hash": password_hash,
    }
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    db.refresh(new_users)
    users_inserted_record = new_users.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_inserted_record": users_inserted_record},
    }
    return res


async def put_users_id(db: Session, raw_data: schemas.PutUsersId):
    id: int = raw_data.id
    role: str = raw_data.role
    first_name: str = raw_data.first_name
    last_name: str = raw_data.last_name
    email: str = raw_data.email
    phone_number: str = raw_data.phone_number
    password_hash: str = raw_data.password_hash
    avatar_url: str = raw_data.avatar_url
    status: str = raw_data.status
    is_verified: int = raw_data.is_verified
    last_login_at: str = raw_data.last_login_at
    created_at: str = raw_data.created_at
    updated_at: str = raw_data.updated_at
    is_deleted: int = raw_data.is_deleted

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "role": role,
            "email": email,
            "status": status,
            "last_name": last_name,
            "avatar_url": avatar_url,
            "created_at": created_at,
            "first_name": first_name,
            "is_deleted": is_deleted,
            "updated_at": updated_at,
            "is_verified": is_verified,
            "phone_number": phone_number,
            "last_login_at": last_login_at,
            "password_hash": password_hash,
        }.items():
            setattr(users_edited_record, key, value)

        db.commit()
        db.refresh(users_edited_record)

        users_edited_record = (
            users_edited_record.to_dict()
            if hasattr(users_edited_record, "to_dict")
            else vars(users_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_edited_record": users_edited_record},
    }
    return res


async def delete_users_id(db: Session, id: int):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        users_deleted = record_to_delete.to_dict()
    else:
        users_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_deleted": users_deleted},
    }
    return res


async def post_restaurants(db: Session, raw_data: schemas.PostRestaurants):
    owner_user_id: int = raw_data.owner_user_id
    name: str = raw_data.name
    description: str = raw_data.description
    cuisine_type: str = raw_data.cuisine_type
    rating: float = raw_data.rating
    review_count: int = raw_data.review_count
    min_order_value: float = raw_data.min_order_value
    delivery_fee: float = raw_data.delivery_fee
    estimated_delivery_time: int = raw_data.estimated_delivery_time
    is_open: int = raw_data.is_open
    status: str = raw_data.status
    logo_url: str = raw_data.logo_url
    banner_url: str = raw_data.banner_url
    created_at: str = raw_data.created_at
    updated_at: str = raw_data.updated_at
    is_deleted: int = raw_data.is_deleted

    record_to_be_added = {
        "name": name,
        "rating": rating,
        "status": status,
        "is_open": is_open,
        "logo_url": logo_url,
        "banner_url": banner_url,
        "created_at": created_at,
        "is_deleted": is_deleted,
        "updated_at": updated_at,
        "description": description,
        "cuisine_type": cuisine_type,
        "delivery_fee": delivery_fee,
        "review_count": review_count,
        "owner_user_id": owner_user_id,
        "min_order_value": min_order_value,
        "estimated_delivery_time": estimated_delivery_time,
    }
    new_restaurants = models.Restaurants(**record_to_be_added)
    db.add(new_restaurants)
    db.commit()
    db.refresh(new_restaurants)
    restaurants_inserted_record = new_restaurants.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"restaurants_inserted_record": restaurants_inserted_record},
    }
    return res


async def delete_restaurants_id(db: Session, id: int):

    query = db.query(models.Restaurants)
    query = query.filter(and_(models.Restaurants.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        restaurants_deleted = record_to_delete.to_dict()
    else:
        restaurants_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"restaurants_deleted": restaurants_deleted},
    }
    return res


async def post_menu_items(db: Session, raw_data: schemas.PostMenuItems):
    restaurant_id: int = raw_data.restaurant_id
    menu_id: int = raw_data.menu_id
    name: str = raw_data.name
    description: str = raw_data.description
    price: float = raw_data.price
    is_vegetarian: int = raw_data.is_vegetarian
    is_available: int = raw_data.is_available
    image_url: str = raw_data.image_url
    calories: int = raw_data.calories
    rating: float = raw_data.rating
    review_count: int = raw_data.review_count
    created_at: str = raw_data.created_at
    updated_at: str = raw_data.updated_at
    is_deleted: int = raw_data.is_deleted

    record_to_be_added = {
        "name": name,
        "price": price,
        "rating": rating,
        "menu_id": menu_id,
        "calories": calories,
        "image_url": image_url,
        "created_at": created_at,
        "is_deleted": is_deleted,
        "updated_at": updated_at,
        "description": description,
        "is_available": is_available,
        "review_count": review_count,
        "is_vegetarian": is_vegetarian,
        "restaurant_id": restaurant_id,
    }
    new_menu_items = models.MenuItems(**record_to_be_added)
    db.add(new_menu_items)
    db.commit()
    db.refresh(new_menu_items)
    menu_items_inserted_record = new_menu_items.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"menu_items_inserted_record": menu_items_inserted_record},
    }
    return res


async def delete_menu_items_id(db: Session, id: int):

    query = db.query(models.MenuItems)
    query = query.filter(and_(models.MenuItems.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        menu_items_deleted = record_to_delete.to_dict()
    else:
        menu_items_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"menu_items_deleted": menu_items_deleted},
    }
    return res


async def get_order_items(db: Session):

    query = db.query(models.OrderItems)

    order_items_all = query.all()
    order_items_all = (
        [new_data.to_dict() for new_data in order_items_all]
        if order_items_all
        else order_items_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"order_items_all": order_items_all},
    }
    return res


async def post_order_items(db: Session, raw_data: schemas.PostOrderItems):
    order_id: int = raw_data.order_id
    menu_item_id: int = raw_data.menu_item_id
    quantity: int = raw_data.quantity
    unit_price: float = raw_data.unit_price
    subtotal: float = raw_data.subtotal
    notes: str = raw_data.notes
    created_at: str = raw_data.created_at
    updated_at: str = raw_data.updated_at

    record_to_be_added = {
        "notes": notes,
        "order_id": order_id,
        "quantity": quantity,
        "subtotal": subtotal,
        "created_at": created_at,
        "unit_price": unit_price,
        "updated_at": updated_at,
        "menu_item_id": menu_item_id,
    }
    new_order_items = models.OrderItems(**record_to_be_added)
    db.add(new_order_items)
    db.commit()
    db.refresh(new_order_items)
    order_items_inserted_record = new_order_items.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"order_items_inserted_record": order_items_inserted_record},
    }
    return res


async def put_order_items_id(db: Session, raw_data: schemas.PutOrderItemsId):
    id: int = raw_data.id
    order_id: int = raw_data.order_id
    menu_item_id: int = raw_data.menu_item_id
    quantity: int = raw_data.quantity
    unit_price: float = raw_data.unit_price
    subtotal: float = raw_data.subtotal
    notes: str = raw_data.notes
    created_at: str = raw_data.created_at
    updated_at: str = raw_data.updated_at

    query = db.query(models.OrderItems)
    query = query.filter(and_(models.OrderItems.id == id))
    order_items_edited_record = query.first()

    if order_items_edited_record:
        for key, value in {
            "id": id,
            "notes": notes,
            "order_id": order_id,
            "quantity": quantity,
            "subtotal": subtotal,
            "created_at": created_at,
            "unit_price": unit_price,
            "updated_at": updated_at,
            "menu_item_id": menu_item_id,
        }.items():
            setattr(order_items_edited_record, key, value)

        db.commit()
        db.refresh(order_items_edited_record)

        order_items_edited_record = (
            order_items_edited_record.to_dict()
            if hasattr(order_items_edited_record, "to_dict")
            else vars(order_items_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"order_items_edited_record": order_items_edited_record},
    }
    return res


async def delete_order_items_id(db: Session, id: int):

    query = db.query(models.OrderItems)
    query = query.filter(and_(models.OrderItems.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        order_items_deleted = record_to_delete.to_dict()
    else:
        order_items_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"order_items_deleted": order_items_deleted},
    }
    return res


async def get_ratings_reviews(db: Session):

    query = db.query(models.RatingsReviews)

    ratings_reviews_all = query.all()
    ratings_reviews_all = (
        [new_data.to_dict() for new_data in ratings_reviews_all]
        if ratings_reviews_all
        else ratings_reviews_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"ratings_reviews_all": ratings_reviews_all},
    }
    return res


async def post_ratings_reviews(db: Session, raw_data: schemas.PostRatingsReviews):
    user_id: int = raw_data.user_id
    order_id: int = raw_data.order_id
    restaurant_id: int = raw_data.restaurant_id
    rating: int = raw_data.rating
    review_text: str = raw_data.review_text
    review_type: str = raw_data.review_type
    is_approved: int = raw_data.is_approved
    response_text: str = raw_data.response_text
    created_at: str = raw_data.created_at
    updated_at: str = raw_data.updated_at
    is_deleted: int = raw_data.is_deleted

    record_to_be_added = {
        "rating": rating,
        "user_id": user_id,
        "order_id": order_id,
        "created_at": created_at,
        "is_deleted": is_deleted,
        "updated_at": updated_at,
        "is_approved": is_approved,
        "review_text": review_text,
        "review_type": review_type,
        "response_text": response_text,
        "restaurant_id": restaurant_id,
    }
    new_ratings_reviews = models.RatingsReviews(**record_to_be_added)
    db.add(new_ratings_reviews)
    db.commit()
    db.refresh(new_ratings_reviews)
    ratings_reviews_inserted_record = new_ratings_reviews.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"ratings_reviews_inserted_record": ratings_reviews_inserted_record},
    }
    return res


async def put_ratings_reviews_id(db: Session, raw_data: schemas.PutRatingsReviewsId):
    id: int = raw_data.id
    user_id: int = raw_data.user_id
    order_id: int = raw_data.order_id
    restaurant_id: int = raw_data.restaurant_id
    rating: int = raw_data.rating
    review_text: str = raw_data.review_text
    review_type: str = raw_data.review_type
    is_approved: int = raw_data.is_approved
    response_text: str = raw_data.response_text
    created_at: str = raw_data.created_at
    updated_at: str = raw_data.updated_at
    is_deleted: int = raw_data.is_deleted

    query = db.query(models.RatingsReviews)
    query = query.filter(and_(models.RatingsReviews.id == id))
    ratings_reviews_edited_record = query.first()

    if ratings_reviews_edited_record:
        for key, value in {
            "id": id,
            "rating": rating,
            "user_id": user_id,
            "order_id": order_id,
            "created_at": created_at,
            "is_deleted": is_deleted,
            "updated_at": updated_at,
            "is_approved": is_approved,
            "review_text": review_text,
            "review_type": review_type,
            "response_text": response_text,
            "restaurant_id": restaurant_id,
        }.items():
            setattr(ratings_reviews_edited_record, key, value)

        db.commit()
        db.refresh(ratings_reviews_edited_record)

        ratings_reviews_edited_record = (
            ratings_reviews_edited_record.to_dict()
            if hasattr(ratings_reviews_edited_record, "to_dict")
            else vars(ratings_reviews_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"ratings_reviews_edited_record": ratings_reviews_edited_record},
    }
    return res


async def delete_ratings_reviews_id(db: Session, id: int):

    query = db.query(models.RatingsReviews)
    query = query.filter(and_(models.RatingsReviews.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        ratings_reviews_deleted = record_to_delete.to_dict()
    else:
        ratings_reviews_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"ratings_reviews_deleted": ratings_reviews_deleted},
    }
    return res


async def get_orders(db: Session):

    query = db.query(models.Orders)

    orders_all = query.all()
    orders_all = (
        [new_data.to_dict() for new_data in orders_all] if orders_all else orders_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"orders_all": orders_all},
    }
    return res


async def post_orders(db: Session, raw_data: schemas.PostOrders):
    customer_user_id: int = raw_data.customer_user_id
    restaurant_id: int = raw_data.restaurant_id
    delivery_agent_user_id: int = raw_data.delivery_agent_user_id
    delivery_address_id: int = raw_data.delivery_address_id
    order_number: str = raw_data.order_number
    status: str = raw_data.status
    total_amount: float = raw_data.total_amount
    subtotal: float = raw_data.subtotal
    delivery_fee: float = raw_data.delivery_fee
    tax_amount: float = raw_data.tax_amount
    discount_amount: float = raw_data.discount_amount
    payment_method: str = raw_data.payment_method
    payment_status: str = raw_data.payment_status
    placed_at: str = raw_data.placed_at
    confirmed_at: str = raw_data.confirmed_at
    delivered_at: str = raw_data.delivered_at
    estimated_delivery_time: str = raw_data.estimated_delivery_time
    notes: str = raw_data.notes
    created_at: str = raw_data.created_at
    updated_at: str = raw_data.updated_at
    is_deleted: int = raw_data.is_deleted

    record_to_be_added = {
        "notes": notes,
        "status": status,
        "subtotal": subtotal,
        "placed_at": placed_at,
        "created_at": created_at,
        "is_deleted": is_deleted,
        "tax_amount": tax_amount,
        "updated_at": updated_at,
        "confirmed_at": confirmed_at,
        "delivered_at": delivered_at,
        "delivery_fee": delivery_fee,
        "order_number": order_number,
        "total_amount": total_amount,
        "restaurant_id": restaurant_id,
        "payment_method": payment_method,
        "payment_status": payment_status,
        "discount_amount": discount_amount,
        "customer_user_id": customer_user_id,
        "delivery_address_id": delivery_address_id,
        "delivery_agent_user_id": delivery_agent_user_id,
        "estimated_delivery_time": estimated_delivery_time,
    }
    new_orders = models.Orders(**record_to_be_added)
    db.add(new_orders)
    db.commit()
    db.refresh(new_orders)
    orders_inserted_record = new_orders.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"orders_inserted_record": orders_inserted_record},
    }
    return res


async def put_orders_id(db: Session, raw_data: schemas.PutOrdersId):
    id: int = raw_data.id
    customer_user_id: int = raw_data.customer_user_id
    restaurant_id: int = raw_data.restaurant_id
    delivery_agent_user_id: int = raw_data.delivery_agent_user_id
    delivery_address_id: int = raw_data.delivery_address_id
    order_number: str = raw_data.order_number
    status: str = raw_data.status
    total_amount: float = raw_data.total_amount
    subtotal: float = raw_data.subtotal
    delivery_fee: float = raw_data.delivery_fee
    tax_amount: float = raw_data.tax_amount
    discount_amount: float = raw_data.discount_amount
    payment_method: str = raw_data.payment_method
    payment_status: str = raw_data.payment_status
    placed_at: str = raw_data.placed_at
    confirmed_at: str = raw_data.confirmed_at
    delivered_at: str = raw_data.delivered_at
    estimated_delivery_time: str = raw_data.estimated_delivery_time
    notes: str = raw_data.notes
    created_at: str = raw_data.created_at
    updated_at: str = raw_data.updated_at
    is_deleted: int = raw_data.is_deleted

    query = db.query(models.Orders)
    query = query.filter(and_(models.Orders.id == id))
    orders_edited_record = query.first()

    if orders_edited_record:
        for key, value in {
            "id": id,
            "notes": notes,
            "status": status,
            "subtotal": subtotal,
            "placed_at": placed_at,
            "created_at": created_at,
            "is_deleted": is_deleted,
            "tax_amount": tax_amount,
            "updated_at": updated_at,
            "confirmed_at": confirmed_at,
            "delivered_at": delivered_at,
            "delivery_fee": delivery_fee,
            "order_number": order_number,
            "total_amount": total_amount,
            "restaurant_id": restaurant_id,
            "payment_method": payment_method,
            "payment_status": payment_status,
            "discount_amount": discount_amount,
            "customer_user_id": customer_user_id,
            "delivery_address_id": delivery_address_id,
            "delivery_agent_user_id": delivery_agent_user_id,
            "estimated_delivery_time": estimated_delivery_time,
        }.items():
            setattr(orders_edited_record, key, value)

        db.commit()
        db.refresh(orders_edited_record)

        orders_edited_record = (
            orders_edited_record.to_dict()
            if hasattr(orders_edited_record, "to_dict")
            else vars(orders_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"orders_edited_record": orders_edited_record},
    }
    return res


async def delete_orders_id(db: Session, id: int):

    query = db.query(models.Orders)
    query = query.filter(and_(models.Orders.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        orders_deleted = record_to_delete.to_dict()
    else:
        orders_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"orders_deleted": orders_deleted},
    }
    return res


async def get_users_id(db: Session, id: int):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    users_one = query.first()

    users_one = (
        (users_one.to_dict() if hasattr(users_one, "to_dict") else vars(users_one))
        if users_one
        else users_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_one": users_one},
    }
    return res


async def get_addresses_id(db: Session, id: int):

    query = db.query(models.Addresses)
    query = query.filter(and_(models.Addresses.id == id))

    addresses_one = query.first()

    addresses_one = (
        (
            addresses_one.to_dict()
            if hasattr(addresses_one, "to_dict")
            else vars(addresses_one)
        )
        if addresses_one
        else addresses_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"addresses_one": addresses_one},
    }
    return res


async def get_menus_id(db: Session, id: int):

    query = db.query(models.Menus)
    query = query.filter(and_(models.Menus.id == id))

    menus_one = query.first()

    menus_one = (
        (menus_one.to_dict() if hasattr(menus_one, "to_dict") else vars(menus_one))
        if menus_one
        else menus_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"menus_one": menus_one},
    }
    return res


async def put_restaurants_id(db: Session, raw_data: schemas.PutRestaurantsId):
    id: int = raw_data.id
    owner_user_id: int = raw_data.owner_user_id
    name: str = raw_data.name
    description: str = raw_data.description
    cuisine_type: str = raw_data.cuisine_type
    rating: float = raw_data.rating
    review_count: int = raw_data.review_count
    min_order_value: float = raw_data.min_order_value
    delivery_fee: float = raw_data.delivery_fee
    estimated_delivery_time: int = raw_data.estimated_delivery_time
    is_open: int = raw_data.is_open
    status: str = raw_data.status
    logo_url: str = raw_data.logo_url
    banner_url: str = raw_data.banner_url
    created_at: str = raw_data.created_at
    updated_at: str = raw_data.updated_at
    is_deleted: int = raw_data.is_deleted

    query = db.query(models.Restaurants)
    query = query.filter(and_(models.Restaurants.id == id))
    restaurants_edited_record = query.first()

    if restaurants_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "rating": rating,
            "status": status,
            "is_open": is_open,
            "logo_url": logo_url,
            "banner_url": banner_url,
            "created_at": created_at,
            "is_deleted": is_deleted,
            "updated_at": updated_at,
            "description": description,
            "cuisine_type": cuisine_type,
            "delivery_fee": delivery_fee,
            "review_count": review_count,
            "owner_user_id": owner_user_id,
            "min_order_value": min_order_value,
            "estimated_delivery_time": estimated_delivery_time,
        }.items():
            setattr(restaurants_edited_record, key, value)

        db.commit()
        db.refresh(restaurants_edited_record)

        restaurants_edited_record = (
            restaurants_edited_record.to_dict()
            if hasattr(restaurants_edited_record, "to_dict")
            else vars(restaurants_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"restaurants_edited_record": restaurants_edited_record},
    }
    return res


async def get_restaurants_id(db: Session, id: int):

    query = db.query(models.Restaurants)
    query = query.filter(and_(models.Restaurants.id == id))

    restaurants_one = query.first()

    restaurants_one = (
        (
            restaurants_one.to_dict()
            if hasattr(restaurants_one, "to_dict")
            else vars(restaurants_one)
        )
        if restaurants_one
        else restaurants_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"restaurants_one": restaurants_one},
    }
    return res


async def put_addresses_id(db: Session, raw_data: schemas.PutAddressesId):
    id: int = raw_data.id
    user_id: int = raw_data.user_id
    restaurant_id: int = raw_data.restaurant_id
    address_line_1: str = raw_data.address_line_1
    address_line_2: str = raw_data.address_line_2
    city: str = raw_data.city
    state: str = raw_data.state
    postal_code: str = raw_data.postal_code
    latitude: float = raw_data.latitude
    longitude: float = raw_data.longitude
    address_type: str = raw_data.address_type
    is_default: int = raw_data.is_default
    created_at: str = raw_data.created_at
    updated_at: str = raw_data.updated_at
    is_deleted: int = raw_data.is_deleted

    query = db.query(models.Addresses)
    query = query.filter(and_(models.Addresses.id == id))
    addresses_edited_record = query.first()

    if addresses_edited_record:
        for key, value in {
            "id": id,
            "city": city,
            "state": state,
            "user_id": user_id,
            "latitude": latitude,
            "longitude": longitude,
            "created_at": created_at,
            "is_default": is_default,
            "is_deleted": is_deleted,
            "updated_at": updated_at,
            "postal_code": postal_code,
            "address_type": address_type,
            "restaurant_id": restaurant_id,
            "address_line_1": address_line_1,
            "address_line_2": address_line_2,
        }.items():
            setattr(addresses_edited_record, key, value)

        db.commit()
        db.refresh(addresses_edited_record)

        addresses_edited_record = (
            addresses_edited_record.to_dict()
            if hasattr(addresses_edited_record, "to_dict")
            else vars(addresses_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"addresses_edited_record": addresses_edited_record},
    }
    return res


async def get_menu_items_id(db: Session, id: int):

    query = db.query(models.MenuItems)
    query = query.filter(and_(models.MenuItems.id == id))

    menu_items_one = query.first()

    menu_items_one = (
        (
            menu_items_one.to_dict()
            if hasattr(menu_items_one, "to_dict")
            else vars(menu_items_one)
        )
        if menu_items_one
        else menu_items_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"menu_items_one": menu_items_one},
    }
    return res


async def put_menu_items_id(db: Session, raw_data: schemas.PutMenuItemsId):
    id: int = raw_data.id
    restaurant_id: int = raw_data.restaurant_id
    menu_id: int = raw_data.menu_id
    name: str = raw_data.name
    description: str = raw_data.description
    price: float = raw_data.price
    is_vegetarian: int = raw_data.is_vegetarian
    is_available: int = raw_data.is_available
    image_url: str = raw_data.image_url
    calories: int = raw_data.calories
    rating: float = raw_data.rating
    review_count: int = raw_data.review_count
    created_at: str = raw_data.created_at
    updated_at: str = raw_data.updated_at
    is_deleted: int = raw_data.is_deleted

    query = db.query(models.MenuItems)
    query = query.filter(and_(models.MenuItems.id == id))
    menu_items_edited_record = query.first()

    if menu_items_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "price": price,
            "rating": rating,
            "menu_id": menu_id,
            "calories": calories,
            "image_url": image_url,
            "created_at": created_at,
            "is_deleted": is_deleted,
            "updated_at": updated_at,
            "description": description,
            "is_available": is_available,
            "review_count": review_count,
            "is_vegetarian": is_vegetarian,
            "restaurant_id": restaurant_id,
        }.items():
            setattr(menu_items_edited_record, key, value)

        db.commit()
        db.refresh(menu_items_edited_record)

        menu_items_edited_record = (
            menu_items_edited_record.to_dict()
            if hasattr(menu_items_edited_record, "to_dict")
            else vars(menu_items_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"menu_items_edited_record": menu_items_edited_record},
    }
    return res


async def get_order_items_id(db: Session, id: int):

    query = db.query(models.OrderItems)
    query = query.filter(and_(models.OrderItems.id == id))

    order_items_one = query.first()

    order_items_one = (
        (
            order_items_one.to_dict()
            if hasattr(order_items_one, "to_dict")
            else vars(order_items_one)
        )
        if order_items_one
        else order_items_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"order_items_one": order_items_one},
    }
    return res


async def get_ratings_reviews_id(db: Session, id: int):

    query = db.query(models.RatingsReviews)
    query = query.filter(and_(models.RatingsReviews.id == id))

    ratings_reviews_one = query.first()

    ratings_reviews_one = (
        (
            ratings_reviews_one.to_dict()
            if hasattr(ratings_reviews_one, "to_dict")
            else vars(ratings_reviews_one)
        )
        if ratings_reviews_one
        else ratings_reviews_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"ratings_reviews_one": ratings_reviews_one},
    }
    return res


async def get_orders_id(db: Session, id: int):

    query = db.query(models.Orders)
    query = query.filter(and_(models.Orders.id == id))

    orders_one = query.first()

    orders_one = (
        (orders_one.to_dict() if hasattr(orders_one, "to_dict") else vars(orders_one))
        if orders_one
        else orders_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"orders_one": orders_one},
    }
    return res
