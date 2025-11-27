from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException
import models, schemas
import boto3
import jwt
from datetime import datetime
import requests
import math
import random
import asyncio
from pathlib import Path


def convert_to_datetime(date_string):
    if date_string is None:
        return None
    from fastapi import HTTPException

    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            date_part = date_string.split("T")[0]
            try:
                return datetime.strptime(date_part, "%Y-%m-%d")
            except ValueError:
                raise HTTPException(
                    status_code=422,
                    detail=f"Improper format in datetime: {date_string}",
                )
    else:
        try:
            return datetime.strptime(date_string, "%Y-%m-%d")
        except ValueError:
            raise HTTPException(
                status_code=422, detail=f"Improper format in datetime: {date_string}"
            )


async def get_food_items(db: Session):

    query = db.query(models.FoodItems)

    food_items_all = query.all()
    food_items_all = (
        [new_data.to_dict() for new_data in food_items_all]
        if food_items_all
        else food_items_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"food_items_all": food_items_all},
    }
    return res


async def get_progress_logs(db: Session):

    query = db.query(models.ProgressLogs)

    progress_logs_all = query.all()
    progress_logs_all = (
        [new_data.to_dict() for new_data in progress_logs_all]
        if progress_logs_all
        else progress_logs_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"progress_logs_all": progress_logs_all},
    }
    return res


async def put_water_entries_id(db: Session, raw_data: schemas.PutWaterEntriesId):
    id: int = raw_data.id
    user_id: int = raw_data.user_id
    logged_at: str = convert_to_datetime(raw_data.logged_at)
    volume_ml: int = raw_data.volume_ml
    daily_goal_ml: int = raw_data.daily_goal_ml

    query = db.query(models.WaterEntries)
    query = query.filter(and_(models.WaterEntries.id == id))
    water_entries_edited_record = query.first()

    if water_entries_edited_record:
        for key, value in {
            "id": id,
            "user_id": user_id,
            "logged_at": logged_at,
            "volume_ml": volume_ml,
            "daily_goal_ml": daily_goal_ml,
        }.items():
            setattr(water_entries_edited_record, key, value)

        db.commit()
        db.refresh(water_entries_edited_record)

        water_entries_edited_record = (
            water_entries_edited_record.to_dict()
            if hasattr(water_entries_edited_record, "to_dict")
            else vars(water_entries_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"water_entries_edited_record": water_entries_edited_record},
    }
    return res


async def post_recipes(db: Session, raw_data: schemas.PostRecipes):
    user_id: int = raw_data.user_id
    name: str = raw_data.name
    serving_count: int = raw_data.serving_count
    total_calories: int = raw_data.total_calories
    total_protein_g: float = raw_data.total_protein_g
    is_template: int = raw_data.is_template
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "name": name,
        "user_id": user_id,
        "created_at": created_at,
        "is_template": is_template,
        "serving_count": serving_count,
        "total_calories": total_calories,
        "total_protein_g": total_protein_g,
    }
    new_recipes = models.Recipes(**record_to_be_added)
    db.add(new_recipes)
    db.commit()
    db.refresh(new_recipes)
    recipes_inserted_record = new_recipes.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"recipes_inserted_record": recipes_inserted_record},
    }
    return res


async def get_progress_logs_id(db: Session, id: int):

    query = db.query(models.ProgressLogs)
    query = query.filter(and_(models.ProgressLogs.id == id))

    progress_logs_one = query.first()

    progress_logs_one = (
        (
            progress_logs_one.to_dict()
            if hasattr(progress_logs_one, "to_dict")
            else vars(progress_logs_one)
        )
        if progress_logs_one
        else progress_logs_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"progress_logs_one": progress_logs_one},
    }
    return res


async def post_progress_logs(db: Session, raw_data: schemas.PostProgressLogs):
    user_id: int = raw_data.user_id
    logged_date: datetime.date = convert_to_datetime(raw_data.logged_date)
    weight_kg: float = raw_data.weight_kg
    body_fat_percent: float = raw_data.body_fat_percent
    waist_cm: float = raw_data.waist_cm
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "user_id": user_id,
        "waist_cm": waist_cm,
        "weight_kg": weight_kg,
        "created_at": created_at,
        "logged_date": logged_date,
        "body_fat_percent": body_fat_percent,
    }
    new_progress_logs = models.ProgressLogs(**record_to_be_added)
    db.add(new_progress_logs)
    db.commit()
    db.refresh(new_progress_logs)
    progress_logs_inserted_record = new_progress_logs.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"progress_logs_inserted_record": progress_logs_inserted_record},
    }
    return res


async def get_recipes(db: Session):

    query = db.query(models.Recipes)

    recipes_all = query.all()
    recipes_all = (
        [new_data.to_dict() for new_data in recipes_all] if recipes_all else recipes_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"recipes_all": recipes_all},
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


async def post_users(db: Session, raw_data: schemas.PostUsers):
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    unit_system: str = raw_data.unit_system
    start_of_day: str = raw_data.start_of_day
    is_premium: int = raw_data.is_premium
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "email": email,
        "created_at": created_at,
        "is_premium": is_premium,
        "unit_system": unit_system,
        "start_of_day": start_of_day,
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
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    unit_system: str = raw_data.unit_system
    start_of_day: str = raw_data.start_of_day
    is_premium: int = raw_data.is_premium
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "email": email,
            "created_at": created_at,
            "is_premium": is_premium,
            "unit_system": unit_system,
            "start_of_day": start_of_day,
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


async def get_food_items_id(db: Session, id: int):

    query = db.query(models.FoodItems)
    query = query.filter(and_(models.FoodItems.id == id))

    food_items_one = query.first()

    food_items_one = (
        (
            food_items_one.to_dict()
            if hasattr(food_items_one, "to_dict")
            else vars(food_items_one)
        )
        if food_items_one
        else food_items_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"food_items_one": food_items_one},
    }
    return res


async def post_food_items(db: Session, raw_data: schemas.PostFoodItems):
    name: str = raw_data.name
    barcode: str = raw_data.barcode
    serving_size_unit: str = raw_data.serving_size_unit
    serving_size_grams: float = raw_data.serving_size_grams
    calories_per_100g: int = raw_data.calories_per_100g
    protein_g_per_100g: float = raw_data.protein_g_per_100g
    is_verified: int = raw_data.is_verified

    record_to_be_added = {
        "name": name,
        "barcode": barcode,
        "is_verified": is_verified,
        "calories_per_100g": calories_per_100g,
        "serving_size_unit": serving_size_unit,
        "protein_g_per_100g": protein_g_per_100g,
        "serving_size_grams": serving_size_grams,
    }
    new_food_items = models.FoodItems(**record_to_be_added)
    db.add(new_food_items)
    db.commit()
    db.refresh(new_food_items)
    food_items_inserted_record = new_food_items.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"food_items_inserted_record": food_items_inserted_record},
    }
    return res


async def put_food_entries_id(db: Session, raw_data: schemas.PutFoodEntriesId):
    id: int = raw_data.id
    user_id: int = raw_data.user_id
    food_item_id: int = raw_data.food_item_id
    recipe_id: int = raw_data.recipe_id
    logged_at: str = convert_to_datetime(raw_data.logged_at)
    meal_type: str = raw_data.meal_type
    quantity: float = raw_data.quantity
    calories_snapshot: int = raw_data.calories_snapshot

    query = db.query(models.FoodEntries)
    query = query.filter(and_(models.FoodEntries.id == id))
    food_entries_edited_record = query.first()

    if food_entries_edited_record:
        for key, value in {
            "id": id,
            "user_id": user_id,
            "quantity": quantity,
            "logged_at": logged_at,
            "meal_type": meal_type,
            "recipe_id": recipe_id,
            "food_item_id": food_item_id,
            "calories_snapshot": calories_snapshot,
        }.items():
            setattr(food_entries_edited_record, key, value)

        db.commit()
        db.refresh(food_entries_edited_record)

        food_entries_edited_record = (
            food_entries_edited_record.to_dict()
            if hasattr(food_entries_edited_record, "to_dict")
            else vars(food_entries_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"food_entries_edited_record": food_entries_edited_record},
    }
    return res


async def delete_food_entries_id(db: Session, id: int):

    query = db.query(models.FoodEntries)
    query = query.filter(and_(models.FoodEntries.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        food_entries_deleted = record_to_delete.to_dict()
    else:
        food_entries_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"food_entries_deleted": food_entries_deleted},
    }
    return res


async def get_water_entries(db: Session):

    query = db.query(models.WaterEntries)

    water_entries_all = query.all()
    water_entries_all = (
        [new_data.to_dict() for new_data in water_entries_all]
        if water_entries_all
        else water_entries_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"water_entries_all": water_entries_all},
    }
    return res


async def get_food_entries_id(db: Session, id: int):

    query = db.query(models.FoodEntries)
    query = query.filter(and_(models.FoodEntries.id == id))

    food_entries_one = query.first()

    food_entries_one = (
        (
            food_entries_one.to_dict()
            if hasattr(food_entries_one, "to_dict")
            else vars(food_entries_one)
        )
        if food_entries_one
        else food_entries_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"food_entries_one": food_entries_one},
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


async def get_food_entries(db: Session):

    query = db.query(models.FoodEntries)

    food_entries_all = query.all()
    food_entries_all = (
        [new_data.to_dict() for new_data in food_entries_all]
        if food_entries_all
        else food_entries_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"food_entries_all": food_entries_all},
    }
    return res


async def get_goals_id(db: Session, id: int):

    query = db.query(models.Goals)
    query = query.filter(and_(models.Goals.id == id))

    goals_one = query.first()

    goals_one = (
        (goals_one.to_dict() if hasattr(goals_one, "to_dict") else vars(goals_one))
        if goals_one
        else goals_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"goals_one": goals_one},
    }
    return res


async def post_food_entries(db: Session, raw_data: schemas.PostFoodEntries):
    user_id: int = raw_data.user_id
    food_item_id: int = raw_data.food_item_id
    recipe_id: int = raw_data.recipe_id
    logged_at: str = convert_to_datetime(raw_data.logged_at)
    meal_type: str = raw_data.meal_type
    quantity: float = raw_data.quantity
    calories_snapshot: int = raw_data.calories_snapshot

    record_to_be_added = {
        "user_id": user_id,
        "quantity": quantity,
        "logged_at": logged_at,
        "meal_type": meal_type,
        "recipe_id": recipe_id,
        "food_item_id": food_item_id,
        "calories_snapshot": calories_snapshot,
    }
    new_food_entries = models.FoodEntries(**record_to_be_added)
    db.add(new_food_entries)
    db.commit()
    db.refresh(new_food_entries)
    food_entries_inserted_record = new_food_entries.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"food_entries_inserted_record": food_entries_inserted_record},
    }
    return res


async def delete_progress_logs_id(db: Session, id: int):

    query = db.query(models.ProgressLogs)
    query = query.filter(and_(models.ProgressLogs.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        progress_logs_deleted = record_to_delete.to_dict()
    else:
        progress_logs_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"progress_logs_deleted": progress_logs_deleted},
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


async def post_goals(db: Session, raw_data: schemas.PostGoals):
    user_id: int = raw_data.user_id
    target_weight_kg: float = raw_data.target_weight_kg
    target_calories: int = raw_data.target_calories
    protein_g: int = raw_data.protein_g
    carbs_g: int = raw_data.carbs_g
    start_date: datetime.date = convert_to_datetime(raw_data.start_date)
    is_active: int = raw_data.is_active

    record_to_be_added = {
        "carbs_g": carbs_g,
        "user_id": user_id,
        "is_active": is_active,
        "protein_g": protein_g,
        "start_date": start_date,
        "target_calories": target_calories,
        "target_weight_kg": target_weight_kg,
    }
    new_goals = models.Goals(**record_to_be_added)
    db.add(new_goals)
    db.commit()
    db.refresh(new_goals)
    goals_inserted_record = new_goals.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"goals_inserted_record": goals_inserted_record},
    }
    return res


async def put_goals_id(db: Session, raw_data: schemas.PutGoalsId):
    id: int = raw_data.id
    user_id: int = raw_data.user_id
    target_weight_kg: float = raw_data.target_weight_kg
    target_calories: int = raw_data.target_calories
    protein_g: int = raw_data.protein_g
    carbs_g: int = raw_data.carbs_g
    start_date: datetime.date = convert_to_datetime(raw_data.start_date)
    is_active: int = raw_data.is_active

    query = db.query(models.Goals)
    query = query.filter(and_(models.Goals.id == id))
    goals_edited_record = query.first()

    if goals_edited_record:
        for key, value in {
            "id": id,
            "carbs_g": carbs_g,
            "user_id": user_id,
            "is_active": is_active,
            "protein_g": protein_g,
            "start_date": start_date,
            "target_calories": target_calories,
            "target_weight_kg": target_weight_kg,
        }.items():
            setattr(goals_edited_record, key, value)

        db.commit()
        db.refresh(goals_edited_record)

        goals_edited_record = (
            goals_edited_record.to_dict()
            if hasattr(goals_edited_record, "to_dict")
            else vars(goals_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"goals_edited_record": goals_edited_record},
    }
    return res


async def put_recipes_id(db: Session, raw_data: schemas.PutRecipesId):
    id: int = raw_data.id
    user_id: int = raw_data.user_id
    name: str = raw_data.name
    serving_count: int = raw_data.serving_count
    total_calories: int = raw_data.total_calories
    total_protein_g: float = raw_data.total_protein_g
    is_template: int = raw_data.is_template
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.Recipes)
    query = query.filter(and_(models.Recipes.id == id))
    recipes_edited_record = query.first()

    if recipes_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "user_id": user_id,
            "created_at": created_at,
            "is_template": is_template,
            "serving_count": serving_count,
            "total_calories": total_calories,
            "total_protein_g": total_protein_g,
        }.items():
            setattr(recipes_edited_record, key, value)

        db.commit()
        db.refresh(recipes_edited_record)

        recipes_edited_record = (
            recipes_edited_record.to_dict()
            if hasattr(recipes_edited_record, "to_dict")
            else vars(recipes_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"recipes_edited_record": recipes_edited_record},
    }
    return res


async def put_food_items_id(db: Session, raw_data: schemas.PutFoodItemsId):
    id: int = raw_data.id
    name: str = raw_data.name
    barcode: str = raw_data.barcode
    serving_size_unit: str = raw_data.serving_size_unit
    serving_size_grams: float = raw_data.serving_size_grams
    calories_per_100g: int = raw_data.calories_per_100g
    protein_g_per_100g: float = raw_data.protein_g_per_100g
    is_verified: int = raw_data.is_verified

    query = db.query(models.FoodItems)
    query = query.filter(and_(models.FoodItems.id == id))
    food_items_edited_record = query.first()

    if food_items_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "barcode": barcode,
            "is_verified": is_verified,
            "calories_per_100g": calories_per_100g,
            "serving_size_unit": serving_size_unit,
            "protein_g_per_100g": protein_g_per_100g,
            "serving_size_grams": serving_size_grams,
        }.items():
            setattr(food_items_edited_record, key, value)

        db.commit()
        db.refresh(food_items_edited_record)

        food_items_edited_record = (
            food_items_edited_record.to_dict()
            if hasattr(food_items_edited_record, "to_dict")
            else vars(food_items_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"food_items_edited_record": food_items_edited_record},
    }
    return res


async def delete_food_items_id(db: Session, id: int):

    query = db.query(models.FoodItems)
    query = query.filter(and_(models.FoodItems.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        food_items_deleted = record_to_delete.to_dict()
    else:
        food_items_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"food_items_deleted": food_items_deleted},
    }
    return res


async def post_water_entries(db: Session, raw_data: schemas.PostWaterEntries):
    user_id: int = raw_data.user_id
    logged_at: str = convert_to_datetime(raw_data.logged_at)
    volume_ml: int = raw_data.volume_ml
    daily_goal_ml: int = raw_data.daily_goal_ml

    record_to_be_added = {
        "user_id": user_id,
        "logged_at": logged_at,
        "volume_ml": volume_ml,
        "daily_goal_ml": daily_goal_ml,
    }
    new_water_entries = models.WaterEntries(**record_to_be_added)
    db.add(new_water_entries)
    db.commit()
    db.refresh(new_water_entries)
    water_entries_inserted_record = new_water_entries.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"water_entries_inserted_record": water_entries_inserted_record},
    }
    return res


async def delete_water_entries_id(db: Session, id: int):

    query = db.query(models.WaterEntries)
    query = query.filter(and_(models.WaterEntries.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        water_entries_deleted = record_to_delete.to_dict()
    else:
        water_entries_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"water_entries_deleted": water_entries_deleted},
    }
    return res


async def get_goals(db: Session):

    query = db.query(models.Goals)

    goals_all = query.all()
    goals_all = (
        [new_data.to_dict() for new_data in goals_all] if goals_all else goals_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"goals_all": goals_all},
    }
    return res


async def get_water_entries_id(db: Session, id: int):

    query = db.query(models.WaterEntries)
    query = query.filter(and_(models.WaterEntries.id == id))

    water_entries_one = query.first()

    water_entries_one = (
        (
            water_entries_one.to_dict()
            if hasattr(water_entries_one, "to_dict")
            else vars(water_entries_one)
        )
        if water_entries_one
        else water_entries_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"water_entries_one": water_entries_one},
    }
    return res


async def get_recipes_id(db: Session, id: int):

    query = db.query(models.Recipes)
    query = query.filter(and_(models.Recipes.id == id))

    recipes_one = query.first()

    recipes_one = (
        (
            recipes_one.to_dict()
            if hasattr(recipes_one, "to_dict")
            else vars(recipes_one)
        )
        if recipes_one
        else recipes_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"recipes_one": recipes_one},
    }
    return res


async def delete_recipes_id(db: Session, id: int):

    query = db.query(models.Recipes)
    query = query.filter(and_(models.Recipes.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        recipes_deleted = record_to_delete.to_dict()
    else:
        recipes_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"recipes_deleted": recipes_deleted},
    }
    return res


async def put_progress_logs_id(db: Session, raw_data: schemas.PutProgressLogsId):
    id: int = raw_data.id
    user_id: int = raw_data.user_id
    logged_date: datetime.date = convert_to_datetime(raw_data.logged_date)
    weight_kg: float = raw_data.weight_kg
    body_fat_percent: float = raw_data.body_fat_percent
    waist_cm: float = raw_data.waist_cm
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.ProgressLogs)
    query = query.filter(and_(models.ProgressLogs.id == id))
    progress_logs_edited_record = query.first()

    if progress_logs_edited_record:
        for key, value in {
            "id": id,
            "user_id": user_id,
            "waist_cm": waist_cm,
            "weight_kg": weight_kg,
            "created_at": created_at,
            "logged_date": logged_date,
            "body_fat_percent": body_fat_percent,
        }.items():
            setattr(progress_logs_edited_record, key, value)

        db.commit()
        db.refresh(progress_logs_edited_record)

        progress_logs_edited_record = (
            progress_logs_edited_record.to_dict()
            if hasattr(progress_logs_edited_record, "to_dict")
            else vars(progress_logs_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"progress_logs_edited_record": progress_logs_edited_record},
    }
    return res


async def delete_goals_id(db: Session, id: int):

    query = db.query(models.Goals)
    query = query.filter(and_(models.Goals.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        goals_deleted = record_to_delete.to_dict()
    else:
        goals_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"goals_deleted": goals_deleted},
    }
    return res
