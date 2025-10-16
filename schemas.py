from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Users(BaseModel):
    role: Optional[str]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    email: Optional[str]=None
    phone_number: Optional[str]=None
    password_hash: Optional[str]=None
    avatar_url: Optional[str]=None
    status: Optional[str]=None
    is_verified: Optional[int]=None
    last_login_at: Optional[Any]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    is_deleted: Optional[int]=None


class ReadUsers(BaseModel):
    role: Optional[str]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    email: Optional[str]=None
    phone_number: Optional[str]=None
    password_hash: Optional[str]=None
    avatar_url: Optional[str]=None
    status: Optional[str]=None
    is_verified: Optional[int]=None
    last_login_at: Optional[Any]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    is_deleted: Optional[int]=None
    class Config:
        from_attributes = True


class Addresses(BaseModel):
    user_id: Optional[int]=None
    restaurant_id: Optional[int]=None
    address_line_1: Optional[str]=None
    address_line_2: Optional[str]=None
    city: Optional[str]=None
    state: Optional[str]=None
    postal_code: Optional[str]=None
    latitude: Optional[float]=None
    longitude: Optional[float]=None
    address_type: Optional[str]=None
    is_default: Optional[int]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    is_deleted: Optional[int]=None


class ReadAddresses(BaseModel):
    user_id: Optional[int]=None
    restaurant_id: Optional[int]=None
    address_line_1: Optional[str]=None
    address_line_2: Optional[str]=None
    city: Optional[str]=None
    state: Optional[str]=None
    postal_code: Optional[str]=None
    latitude: Optional[float]=None
    longitude: Optional[float]=None
    address_type: Optional[str]=None
    is_default: Optional[int]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    is_deleted: Optional[int]=None
    class Config:
        from_attributes = True


class Restaurants(BaseModel):
    owner_user_id: Optional[int]=None
    name: Optional[str]=None
    description: Optional[str]=None
    cuisine_type: Optional[str]=None
    rating: Optional[float]=None
    review_count: Optional[int]=None
    min_order_value: Optional[float]=None
    delivery_fee: Optional[float]=None
    estimated_delivery_time: Optional[int]=None
    is_open: Optional[int]=None
    status: Optional[str]=None
    logo_url: Optional[str]=None
    banner_url: Optional[str]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    is_deleted: Optional[int]=None


class ReadRestaurants(BaseModel):
    owner_user_id: Optional[int]=None
    name: Optional[str]=None
    description: Optional[str]=None
    cuisine_type: Optional[str]=None
    rating: Optional[float]=None
    review_count: Optional[int]=None
    min_order_value: Optional[float]=None
    delivery_fee: Optional[float]=None
    estimated_delivery_time: Optional[int]=None
    is_open: Optional[int]=None
    status: Optional[str]=None
    logo_url: Optional[str]=None
    banner_url: Optional[str]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    is_deleted: Optional[int]=None
    class Config:
        from_attributes = True


class Menus(BaseModel):
    restaurant_id: Optional[int]=None
    name: Optional[str]=None
    description: Optional[str]=None
    is_active: Optional[int]=None
    sort_order: Optional[int]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    is_deleted: Optional[int]=None


class ReadMenus(BaseModel):
    restaurant_id: Optional[int]=None
    name: Optional[str]=None
    description: Optional[str]=None
    is_active: Optional[int]=None
    sort_order: Optional[int]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    is_deleted: Optional[int]=None
    class Config:
        from_attributes = True


class MenuItems(BaseModel):
    restaurant_id: Optional[int]=None
    menu_id: Optional[int]=None
    name: Optional[str]=None
    description: Optional[str]=None
    price: Optional[float]=None
    is_vegetarian: Optional[int]=None
    is_available: Optional[int]=None
    image_url: Optional[str]=None
    calories: Optional[int]=None
    rating: Optional[float]=None
    review_count: Optional[int]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    is_deleted: Optional[int]=None


class ReadMenuItems(BaseModel):
    restaurant_id: Optional[int]=None
    menu_id: Optional[int]=None
    name: Optional[str]=None
    description: Optional[str]=None
    price: Optional[float]=None
    is_vegetarian: Optional[int]=None
    is_available: Optional[int]=None
    image_url: Optional[str]=None
    calories: Optional[int]=None
    rating: Optional[float]=None
    review_count: Optional[int]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    is_deleted: Optional[int]=None
    class Config:
        from_attributes = True


class Orders(BaseModel):
    customer_user_id: Optional[int]=None
    restaurant_id: Optional[int]=None
    delivery_agent_user_id: Optional[int]=None
    delivery_address_id: Optional[int]=None
    order_number: Optional[str]=None
    status: Optional[str]=None
    total_amount: Optional[float]=None
    subtotal: Optional[float]=None
    delivery_fee: Optional[float]=None
    tax_amount: Optional[float]=None
    discount_amount: Optional[float]=None
    payment_method: Optional[str]=None
    payment_status: Optional[str]=None
    placed_at: Optional[Any]=None
    confirmed_at: Optional[Any]=None
    delivered_at: Optional[Any]=None
    estimated_delivery_time: Optional[Any]=None
    notes: Optional[str]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    is_deleted: Optional[int]=None


class ReadOrders(BaseModel):
    customer_user_id: Optional[int]=None
    restaurant_id: Optional[int]=None
    delivery_agent_user_id: Optional[int]=None
    delivery_address_id: Optional[int]=None
    order_number: Optional[str]=None
    status: Optional[str]=None
    total_amount: Optional[float]=None
    subtotal: Optional[float]=None
    delivery_fee: Optional[float]=None
    tax_amount: Optional[float]=None
    discount_amount: Optional[float]=None
    payment_method: Optional[str]=None
    payment_status: Optional[str]=None
    placed_at: Optional[Any]=None
    confirmed_at: Optional[Any]=None
    delivered_at: Optional[Any]=None
    estimated_delivery_time: Optional[Any]=None
    notes: Optional[str]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    is_deleted: Optional[int]=None
    class Config:
        from_attributes = True


class OrderItems(BaseModel):
    order_id: Optional[int]=None
    menu_item_id: Optional[int]=None
    quantity: Optional[int]=None
    unit_price: Optional[float]=None
    subtotal: Optional[float]=None
    notes: Optional[str]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None


class ReadOrderItems(BaseModel):
    order_id: Optional[int]=None
    menu_item_id: Optional[int]=None
    quantity: Optional[int]=None
    unit_price: Optional[float]=None
    subtotal: Optional[float]=None
    notes: Optional[str]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    class Config:
        from_attributes = True


class RatingsReviews(BaseModel):
    user_id: Optional[int]=None
    order_id: Optional[int]=None
    restaurant_id: Optional[int]=None
    rating: Optional[int]=None
    review_text: Optional[str]=None
    review_type: Optional[str]=None
    is_approved: Optional[int]=None
    response_text: Optional[str]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    is_deleted: Optional[int]=None


class ReadRatingsReviews(BaseModel):
    user_id: Optional[int]=None
    order_id: Optional[int]=None
    restaurant_id: Optional[int]=None
    rating: Optional[int]=None
    review_text: Optional[str]=None
    review_type: Optional[str]=None
    is_approved: Optional[int]=None
    response_text: Optional[str]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    is_deleted: Optional[int]=None
    class Config:
        from_attributes = True




class PostAddresses(BaseModel):
    user_id: Optional[int]=None
    restaurant_id: Optional[int]=None
    address_line_1: Optional[str]=None
    address_line_2: Optional[str]=None
    city: Optional[str]=None
    state: Optional[str]=None
    postal_code: Optional[str]=None
    latitude: Optional[Any]=None
    longitude: Optional[Any]=None
    address_type: Optional[str]=None
    is_default: Optional[int]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None
    is_deleted: Optional[int]=None

    class Config:
        from_attributes = True



class PostMenus(BaseModel):
    restaurant_id: Optional[int]=None
    name: Optional[str]=None
    description: Optional[str]=None
    is_active: Optional[int]=None
    sort_order: Optional[int]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None
    is_deleted: Optional[int]=None

    class Config:
        from_attributes = True



class PutMenusId(BaseModel):
    id: Optional[int]=None
    restaurant_id: Optional[int]=None
    name: Optional[str]=None
    description: Optional[str]=None
    is_active: Optional[int]=None
    sort_order: Optional[int]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None
    is_deleted: Optional[int]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    role: Optional[str]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    email: Optional[str]=None
    phone_number: Optional[str]=None
    password_hash: Optional[str]=None
    avatar_url: Optional[str]=None
    status: Optional[str]=None
    is_verified: Optional[int]=None
    last_login_at: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None
    is_deleted: Optional[int]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: Optional[int]=None
    role: Optional[str]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    email: Optional[str]=None
    phone_number: Optional[str]=None
    password_hash: Optional[str]=None
    avatar_url: Optional[str]=None
    status: Optional[str]=None
    is_verified: Optional[int]=None
    last_login_at: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None
    is_deleted: Optional[int]=None

    class Config:
        from_attributes = True



class PostRestaurants(BaseModel):
    owner_user_id: Optional[int]=None
    name: Optional[str]=None
    description: Optional[str]=None
    cuisine_type: Optional[str]=None
    rating: Optional[Any]=None
    review_count: Optional[int]=None
    min_order_value: Optional[Any]=None
    delivery_fee: Optional[Any]=None
    estimated_delivery_time: Optional[int]=None
    is_open: Optional[int]=None
    status: Optional[str]=None
    logo_url: Optional[str]=None
    banner_url: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None
    is_deleted: Optional[int]=None

    class Config:
        from_attributes = True



class PostMenuItems(BaseModel):
    restaurant_id: Optional[int]=None
    menu_id: Optional[int]=None
    name: Optional[str]=None
    description: Optional[str]=None
    price: Optional[Any]=None
    is_vegetarian: Optional[int]=None
    is_available: Optional[int]=None
    image_url: Optional[str]=None
    calories: Optional[int]=None
    rating: Optional[Any]=None
    review_count: Optional[int]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None
    is_deleted: Optional[int]=None

    class Config:
        from_attributes = True



class PostOrderItems(BaseModel):
    order_id: Optional[int]=None
    menu_item_id: Optional[int]=None
    quantity: Optional[int]=None
    unit_price: Optional[Any]=None
    subtotal: Optional[Any]=None
    notes: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutOrderItemsId(BaseModel):
    id: Optional[int]=None
    order_id: Optional[int]=None
    menu_item_id: Optional[int]=None
    quantity: Optional[int]=None
    unit_price: Optional[Any]=None
    subtotal: Optional[Any]=None
    notes: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostRatingsReviews(BaseModel):
    user_id: Optional[int]=None
    order_id: Optional[int]=None
    restaurant_id: Optional[int]=None
    rating: Optional[int]=None
    review_text: Optional[str]=None
    review_type: Optional[str]=None
    is_approved: Optional[int]=None
    response_text: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None
    is_deleted: Optional[int]=None

    class Config:
        from_attributes = True



class PutRatingsReviewsId(BaseModel):
    id: Optional[int]=None
    user_id: Optional[int]=None
    order_id: Optional[int]=None
    restaurant_id: Optional[int]=None
    rating: Optional[int]=None
    review_text: Optional[str]=None
    review_type: Optional[str]=None
    is_approved: Optional[int]=None
    response_text: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None
    is_deleted: Optional[int]=None

    class Config:
        from_attributes = True



class PostOrders(BaseModel):
    customer_user_id: Optional[int]=None
    restaurant_id: Optional[int]=None
    delivery_agent_user_id: Optional[int]=None
    delivery_address_id: Optional[int]=None
    order_number: Optional[str]=None
    status: Optional[str]=None
    total_amount: Optional[Any]=None
    subtotal: Optional[Any]=None
    delivery_fee: Optional[Any]=None
    tax_amount: Optional[Any]=None
    discount_amount: Optional[Any]=None
    payment_method: Optional[str]=None
    payment_status: Optional[str]=None
    placed_at: Optional[str]=None
    confirmed_at: Optional[str]=None
    delivered_at: Optional[str]=None
    estimated_delivery_time: Optional[str]=None
    notes: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None
    is_deleted: Optional[int]=None

    class Config:
        from_attributes = True



class PutOrdersId(BaseModel):
    id: Optional[int]=None
    customer_user_id: Optional[int]=None
    restaurant_id: Optional[int]=None
    delivery_agent_user_id: Optional[int]=None
    delivery_address_id: Optional[int]=None
    order_number: Optional[str]=None
    status: Optional[str]=None
    total_amount: Optional[Any]=None
    subtotal: Optional[Any]=None
    delivery_fee: Optional[Any]=None
    tax_amount: Optional[Any]=None
    discount_amount: Optional[Any]=None
    payment_method: Optional[str]=None
    payment_status: Optional[str]=None
    placed_at: Optional[str]=None
    confirmed_at: Optional[str]=None
    delivered_at: Optional[str]=None
    estimated_delivery_time: Optional[str]=None
    notes: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None
    is_deleted: Optional[int]=None

    class Config:
        from_attributes = True



class PutRestaurantsId(BaseModel):
    id: Optional[int]=None
    owner_user_id: Optional[int]=None
    name: Optional[str]=None
    description: Optional[str]=None
    cuisine_type: Optional[str]=None
    rating: Optional[Any]=None
    review_count: Optional[int]=None
    min_order_value: Optional[Any]=None
    delivery_fee: Optional[Any]=None
    estimated_delivery_time: Optional[int]=None
    is_open: Optional[int]=None
    status: Optional[str]=None
    logo_url: Optional[str]=None
    banner_url: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None
    is_deleted: Optional[int]=None

    class Config:
        from_attributes = True



class PutAddressesId(BaseModel):
    id: Optional[int]=None
    user_id: Optional[int]=None
    restaurant_id: Optional[int]=None
    address_line_1: Optional[str]=None
    address_line_2: Optional[str]=None
    city: Optional[str]=None
    state: Optional[str]=None
    postal_code: Optional[str]=None
    latitude: Optional[Any]=None
    longitude: Optional[Any]=None
    address_type: Optional[str]=None
    is_default: Optional[int]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None
    is_deleted: Optional[int]=None

    class Config:
        from_attributes = True



class PutMenuItemsId(BaseModel):
    id: Optional[int]=None
    restaurant_id: Optional[int]=None
    menu_id: Optional[int]=None
    name: Optional[str]=None
    description: Optional[str]=None
    price: Optional[Any]=None
    is_vegetarian: Optional[int]=None
    is_available: Optional[int]=None
    image_url: Optional[str]=None
    calories: Optional[int]=None
    rating: Optional[Any]=None
    review_count: Optional[int]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None
    is_deleted: Optional[int]=None

    class Config:
        from_attributes = True

