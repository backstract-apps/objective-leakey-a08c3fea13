from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Users(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    unit_system: Optional[str]=None
    start_of_day: Optional[str]=None
    is_premium: Optional[int]=None
    created_at: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    unit_system: Optional[str]=None
    start_of_day: Optional[str]=None
    is_premium: Optional[int]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Goals(BaseModel):
    user_id: Optional[int]=None
    target_weight_kg: Optional[float]=None
    target_calories: Optional[int]=None
    protein_g: Optional[int]=None
    carbs_g: Optional[int]=None
    start_date: Optional[datetime.date]=None
    is_active: Optional[int]=None


class ReadGoals(BaseModel):
    user_id: Optional[int]=None
    target_weight_kg: Optional[float]=None
    target_calories: Optional[int]=None
    protein_g: Optional[int]=None
    carbs_g: Optional[int]=None
    start_date: Optional[datetime.date]=None
    is_active: Optional[int]=None
    class Config:
        from_attributes = True


class FoodItems(BaseModel):
    name: Optional[str]=None
    barcode: Optional[str]=None
    serving_size_unit: Optional[str]=None
    serving_size_grams: Optional[float]=None
    calories_per_100g: Optional[int]=None
    protein_g_per_100g: Optional[float]=None
    is_verified: Optional[int]=None


class ReadFoodItems(BaseModel):
    name: Optional[str]=None
    barcode: Optional[str]=None
    serving_size_unit: Optional[str]=None
    serving_size_grams: Optional[float]=None
    calories_per_100g: Optional[int]=None
    protein_g_per_100g: Optional[float]=None
    is_verified: Optional[int]=None
    class Config:
        from_attributes = True


class Recipes(BaseModel):
    user_id: Optional[int]=None
    name: Optional[str]=None
    serving_count: Optional[int]=None
    total_calories: Optional[int]=None
    total_protein_g: Optional[float]=None
    is_template: Optional[int]=None
    created_at: Optional[Any]=None


class ReadRecipes(BaseModel):
    user_id: Optional[int]=None
    name: Optional[str]=None
    serving_count: Optional[int]=None
    total_calories: Optional[int]=None
    total_protein_g: Optional[float]=None
    is_template: Optional[int]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class FoodEntries(BaseModel):
    user_id: Optional[int]=None
    food_item_id: Optional[int]=None
    recipe_id: Optional[int]=None
    logged_at: Optional[Any]=None
    meal_type: Optional[str]=None
    quantity: Optional[float]=None
    calories_snapshot: Optional[int]=None


class ReadFoodEntries(BaseModel):
    user_id: Optional[int]=None
    food_item_id: Optional[int]=None
    recipe_id: Optional[int]=None
    logged_at: Optional[Any]=None
    meal_type: Optional[str]=None
    quantity: Optional[float]=None
    calories_snapshot: Optional[int]=None
    class Config:
        from_attributes = True


class ProgressLogs(BaseModel):
    user_id: Optional[int]=None
    logged_date: Optional[datetime.date]=None
    weight_kg: Optional[float]=None
    body_fat_percent: Optional[float]=None
    waist_cm: Optional[float]=None
    created_at: Optional[Any]=None


class ReadProgressLogs(BaseModel):
    user_id: Optional[int]=None
    logged_date: Optional[datetime.date]=None
    weight_kg: Optional[float]=None
    body_fat_percent: Optional[float]=None
    waist_cm: Optional[float]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class WaterEntries(BaseModel):
    user_id: Optional[int]=None
    logged_at: Optional[Any]=None
    volume_ml: Optional[int]=None
    daily_goal_ml: Optional[int]=None


class ReadWaterEntries(BaseModel):
    user_id: Optional[int]=None
    logged_at: Optional[Any]=None
    volume_ml: Optional[int]=None
    daily_goal_ml: Optional[int]=None
    class Config:
        from_attributes = True




class PutWaterEntriesId(BaseModel):
    id: Optional[int]=None
    user_id: Optional[int]=None
    logged_at: Optional[str]=None
    volume_ml: Optional[int]=None
    daily_goal_ml: Optional[int]=None

    class Config:
        from_attributes = True



class PostRecipes(BaseModel):
    user_id: Optional[int]=None
    name: Optional[str]=None
    serving_count: Optional[int]=None
    total_calories: Optional[int]=None
    total_protein_g: Optional[Any]=None
    is_template: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostProgressLogs(BaseModel):
    user_id: Optional[int]=None
    logged_date: Optional[Any]=None
    weight_kg: Optional[Any]=None
    body_fat_percent: Optional[Any]=None
    waist_cm: Optional[Any]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    unit_system: Optional[str]=None
    start_of_day: Optional[str]=None
    is_premium: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: Optional[int]=None
    email: Optional[str]=None
    password_hash: Optional[str]=None
    unit_system: Optional[str]=None
    start_of_day: Optional[str]=None
    is_premium: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostFoodItems(BaseModel):
    name: Optional[str]=None
    barcode: Optional[str]=None
    serving_size_unit: Optional[str]=None
    serving_size_grams: Optional[Any]=None
    calories_per_100g: Optional[int]=None
    protein_g_per_100g: Optional[Any]=None
    is_verified: Optional[int]=None

    class Config:
        from_attributes = True



class PutFoodEntriesId(BaseModel):
    id: Optional[int]=None
    user_id: Optional[int]=None
    food_item_id: Optional[int]=None
    recipe_id: Optional[int]=None
    logged_at: Optional[str]=None
    meal_type: Optional[str]=None
    quantity: Optional[Any]=None
    calories_snapshot: Optional[int]=None

    class Config:
        from_attributes = True



class PostFoodEntries(BaseModel):
    user_id: Optional[int]=None
    food_item_id: Optional[int]=None
    recipe_id: Optional[int]=None
    logged_at: Optional[str]=None
    meal_type: Optional[str]=None
    quantity: Optional[Any]=None
    calories_snapshot: Optional[int]=None

    class Config:
        from_attributes = True



class PostGoals(BaseModel):
    user_id: Optional[int]=None
    target_weight_kg: Optional[Any]=None
    target_calories: Optional[int]=None
    protein_g: Optional[int]=None
    carbs_g: Optional[int]=None
    start_date: Optional[Any]=None
    is_active: Optional[int]=None

    class Config:
        from_attributes = True



class PutGoalsId(BaseModel):
    id: Optional[int]=None
    user_id: Optional[int]=None
    target_weight_kg: Optional[Any]=None
    target_calories: Optional[int]=None
    protein_g: Optional[int]=None
    carbs_g: Optional[int]=None
    start_date: Optional[Any]=None
    is_active: Optional[int]=None

    class Config:
        from_attributes = True



class PutRecipesId(BaseModel):
    id: Optional[int]=None
    user_id: Optional[int]=None
    name: Optional[str]=None
    serving_count: Optional[int]=None
    total_calories: Optional[int]=None
    total_protein_g: Optional[Any]=None
    is_template: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutFoodItemsId(BaseModel):
    id: Optional[int]=None
    name: Optional[str]=None
    barcode: Optional[str]=None
    serving_size_unit: Optional[str]=None
    serving_size_grams: Optional[Any]=None
    calories_per_100g: Optional[int]=None
    protein_g_per_100g: Optional[Any]=None
    is_verified: Optional[int]=None

    class Config:
        from_attributes = True



class PostWaterEntries(BaseModel):
    user_id: Optional[int]=None
    logged_at: Optional[str]=None
    volume_ml: Optional[int]=None
    daily_goal_ml: Optional[int]=None

    class Config:
        from_attributes = True



class PutProgressLogsId(BaseModel):
    id: Optional[int]=None
    user_id: Optional[int]=None
    logged_date: Optional[Any]=None
    weight_kg: Optional[Any]=None
    body_fat_percent: Optional[Any]=None
    waist_cm: Optional[Any]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetProgressLogsIdQueryParams(BaseModel):
    """Query parameter validation for get_progress_logs_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetFoodItemsIdQueryParams(BaseModel):
    """Query parameter validation for get_food_items_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteFoodEntriesIdQueryParams(BaseModel):
    """Query parameter validation for delete_food_entries_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetFoodEntriesIdQueryParams(BaseModel):
    """Query parameter validation for get_food_entries_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetGoalsIdQueryParams(BaseModel):
    """Query parameter validation for get_goals_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteProgressLogsIdQueryParams(BaseModel):
    """Query parameter validation for delete_progress_logs_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteFoodItemsIdQueryParams(BaseModel):
    """Query parameter validation for delete_food_items_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteWaterEntriesIdQueryParams(BaseModel):
    """Query parameter validation for delete_water_entries_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetWaterEntriesIdQueryParams(BaseModel):
    """Query parameter validation for get_water_entries_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetRecipesIdQueryParams(BaseModel):
    """Query parameter validation for get_recipes_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteRecipesIdQueryParams(BaseModel):
    """Query parameter validation for delete_recipes_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteGoalsIdQueryParams(BaseModel):
    """Query parameter validation for delete_goals_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
