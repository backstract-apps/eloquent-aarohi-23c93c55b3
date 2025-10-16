from fastapi import APIRouter, Request, Depends, HTTPException, UploadFile,Query, Form
from sqlalchemy.orm import Session
from typing import List,Annotated
import service, models, schemas
from fastapi import Query
from database import SessionLocal, engine
models.Base.metadata.create_all(bind=engine)

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.get('/restaurants/')
async def get_restaurants(db: Session = Depends(get_db)):
    try:
        return await service.get_restaurants(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/menu_items/')
async def get_menu_items(db: Session = Depends(get_db)):
    try:
        return await service.get_menu_items(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/addresses/')
async def get_addresses(db: Session = Depends(get_db)):
    try:
        return await service.get_addresses(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/addresses/')
async def post_addresses(raw_data: schemas.PostAddresses, db: Session = Depends(get_db)):
    try:
        return await service.post_addresses(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/addresses/id/')
async def delete_addresses_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_addresses_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/menus/')
async def get_menus(db: Session = Depends(get_db)):
    try:
        return await service.get_menus(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/menus/')
async def post_menus(raw_data: schemas.PostMenus, db: Session = Depends(get_db)):
    try:
        return await service.post_menus(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/menus/id/')
async def put_menus_id(raw_data: schemas.PutMenusId, db: Session = Depends(get_db)):
    try:
        return await service.put_menus_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/menus/id/')
async def delete_menus_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_menus_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/users/')
async def get_users(db: Session = Depends(get_db)):
    try:
        return await service.get_users(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/users/')
async def post_users(raw_data: schemas.PostUsers, db: Session = Depends(get_db)):
    try:
        return await service.post_users(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/users/id/')
async def put_users_id(raw_data: schemas.PutUsersId, db: Session = Depends(get_db)):
    try:
        return await service.put_users_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/users/id/')
async def delete_users_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_users_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/restaurants/')
async def post_restaurants(raw_data: schemas.PostRestaurants, db: Session = Depends(get_db)):
    try:
        return await service.post_restaurants(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/restaurants/id/')
async def delete_restaurants_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_restaurants_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/menu_items/')
async def post_menu_items(raw_data: schemas.PostMenuItems, db: Session = Depends(get_db)):
    try:
        return await service.post_menu_items(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/menu_items/id/')
async def delete_menu_items_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_menu_items_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/order_items/')
async def get_order_items(db: Session = Depends(get_db)):
    try:
        return await service.get_order_items(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/order_items/')
async def post_order_items(raw_data: schemas.PostOrderItems, db: Session = Depends(get_db)):
    try:
        return await service.post_order_items(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/order_items/id/')
async def put_order_items_id(raw_data: schemas.PutOrderItemsId, db: Session = Depends(get_db)):
    try:
        return await service.put_order_items_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/order_items/id/')
async def delete_order_items_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_order_items_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/ratings_reviews/')
async def get_ratings_reviews(db: Session = Depends(get_db)):
    try:
        return await service.get_ratings_reviews(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/ratings_reviews/')
async def post_ratings_reviews(raw_data: schemas.PostRatingsReviews, db: Session = Depends(get_db)):
    try:
        return await service.post_ratings_reviews(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/ratings_reviews/id/')
async def put_ratings_reviews_id(raw_data: schemas.PutRatingsReviewsId, db: Session = Depends(get_db)):
    try:
        return await service.put_ratings_reviews_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/ratings_reviews/id/')
async def delete_ratings_reviews_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_ratings_reviews_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/orders/')
async def get_orders(db: Session = Depends(get_db)):
    try:
        return await service.get_orders(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/orders/')
async def post_orders(raw_data: schemas.PostOrders, db: Session = Depends(get_db)):
    try:
        return await service.post_orders(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/orders/id/')
async def put_orders_id(raw_data: schemas.PutOrdersId, db: Session = Depends(get_db)):
    try:
        return await service.put_orders_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/orders/id/')
async def delete_orders_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_orders_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/users/id/')
async def get_users_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_users_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/addresses/id/')
async def get_addresses_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_addresses_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/menus/id/')
async def get_menus_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_menus_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/restaurants/id/')
async def put_restaurants_id(raw_data: schemas.PutRestaurantsId, db: Session = Depends(get_db)):
    try:
        return await service.put_restaurants_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/restaurants/id/')
async def get_restaurants_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_restaurants_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/addresses/id/')
async def put_addresses_id(raw_data: schemas.PutAddressesId, db: Session = Depends(get_db)):
    try:
        return await service.put_addresses_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/menu_items/id/')
async def get_menu_items_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_menu_items_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/menu_items/id/')
async def put_menu_items_id(raw_data: schemas.PutMenuItemsId, db: Session = Depends(get_db)):
    try:
        return await service.put_menu_items_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/order_items/id/')
async def get_order_items_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_order_items_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/ratings_reviews/id/')
async def get_ratings_reviews_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_ratings_reviews_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/orders/id/')
async def get_orders_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_orders_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

