from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class Users(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Profiles(BaseModel):
    user_id: Optional[Union[int, float]]=None
    age: Optional[Union[int, float]]=None
    target_calories: Optional[Union[int, float]]=None
    target_weight: Optional[float]=None
    activity_level: Optional[str]=None


class ReadProfiles(BaseModel):
    user_id: Optional[Union[int, float]]=None
    age: Optional[Union[int, float]]=None
    target_calories: Optional[Union[int, float]]=None
    target_weight: Optional[float]=None
    activity_level: Optional[str]=None
    class Config:
        from_attributes = True


class FoodItems(BaseModel):
    name: Optional[str]=None
    calories: Optional[Union[int, float]]=None
    protein: Optional[float]=None
    carbs: Optional[float]=None
    fats: Optional[float]=None


class ReadFoodItems(BaseModel):
    name: Optional[str]=None
    calories: Optional[Union[int, float]]=None
    protein: Optional[float]=None
    carbs: Optional[float]=None
    fats: Optional[float]=None
    class Config:
        from_attributes = True


class MealLogs(BaseModel):
    user_id: Optional[Union[int, float]]=None
    food_id: Optional[Union[int, float]]=None
    log_date_dt: Optional[Any]=None
    meal_type: Optional[str]=None
    servings: Optional[float]=None


class ReadMealLogs(BaseModel):
    user_id: Optional[Union[int, float]]=None
    food_id: Optional[Union[int, float]]=None
    log_date_dt: Optional[Any]=None
    meal_type: Optional[str]=None
    servings: Optional[float]=None
    class Config:
        from_attributes = True


class WeightLogs(BaseModel):
    user_id: Optional[Union[int, float]]=None
    weight_value: Optional[float]=None
    recorded_at_dt: Optional[Any]=None


class ReadWeightLogs(BaseModel):
    user_id: Optional[Union[int, float]]=None
    weight_value: Optional[float]=None
    recorded_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PostUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: Union[int, float] = Field(...)
    email: Optional[str]=None
    password: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostWeightLogs(BaseModel):
    user_id: Optional[Union[int, float]]=None
    weight_value: Optional[Any]=None
    recorded_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutWeightLogsId(BaseModel):
    id: Union[int, float] = Field(...)
    user_id: Optional[Union[int, float]]=None
    weight_value: Optional[Any]=None
    recorded_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostMealLogs(BaseModel):
    user_id: Optional[Union[int, float]]=None
    food_id: Optional[Union[int, float]]=None
    log_date_dt: Optional[str]=None
    meal_type: Optional[str]=None
    servings: Optional[Any]=None

    class Config:
        from_attributes = True



class PutMealLogsId(BaseModel):
    id: Union[int, float] = Field(...)
    user_id: Optional[Union[int, float]]=None
    food_id: Optional[Union[int, float]]=None
    log_date_dt: Optional[str]=None
    meal_type: Optional[str]=None
    servings: Optional[Any]=None

    class Config:
        from_attributes = True



class PostFoodItems(BaseModel):
    name: Optional[str]=None
    calories: Optional[Union[int, float]]=None
    protein: Optional[Any]=None
    carbs: Optional[Any]=None
    fats: Optional[Any]=None

    class Config:
        from_attributes = True



class PutFoodItemsId(BaseModel):
    id: Union[int, float] = Field(...)
    name: Optional[str]=None
    calories: Optional[Union[int, float]]=None
    protein: Optional[Any]=None
    carbs: Optional[Any]=None
    fats: Optional[Any]=None

    class Config:
        from_attributes = True



class PostProfiles(BaseModel):
    user_id: Optional[Union[int, float]]=None
    age: Optional[Union[int, float]]=None
    target_calories: Optional[Union[int, float]]=None
    target_weight: Optional[Any]=None
    activity_level: Optional[str]=None

    class Config:
        from_attributes = True



class PutProfilesId(BaseModel):
    id: Union[int, float] = Field(...)
    user_id: Optional[Union[int, float]]=None
    age: Optional[Union[int, float]]=None
    target_calories: Optional[Union[int, float]]=None
    target_weight: Optional[Any]=None
    activity_level: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetWeightLogsIdQueryParams(BaseModel):
    """Query parameter validation for get_weight_logs_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteWeightLogsIdQueryParams(BaseModel):
    """Query parameter validation for delete_weight_logs_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetMealLogsIdQueryParams(BaseModel):
    """Query parameter validation for get_meal_logs_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteMealLogsIdQueryParams(BaseModel):
    """Query parameter validation for delete_meal_logs_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetFoodItemsIdQueryParams(BaseModel):
    """Query parameter validation for get_food_items_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteFoodItemsIdQueryParams(BaseModel):
    """Query parameter validation for delete_food_items_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetProfilesIdQueryParams(BaseModel):
    """Query parameter validation for get_profiles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteProfilesIdQueryParams(BaseModel):
    """Query parameter validation for delete_profiles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
