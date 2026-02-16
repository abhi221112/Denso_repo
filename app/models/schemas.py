"""
Pydantic models for request/response validation
"""
from pydantic import BaseModel, Field, EmailStr
from typing import Optional
from datetime import datetime


class LoginRequest(BaseModel):
    """Login request model (from headers)"""
    user_id: str = Field(..., description="User ID")
    password: str = Field(..., description="User password")
    db_type: str = Field(..., description="Database type")


class ChangePasswordRequest(BaseModel):
    """Change password request model"""
    user_id: str = Field(..., description="User ID")
    password: str = Field(..., description="Current password")
    db_type: str = Field(..., description="Database type")
    new_password: str = Field(..., description="New password")


class CreateUserRequest(BaseModel):
    """Create user request model"""
    user_id: str = Field(..., alias="USER_ID", description="User ID")
    password: str = Field(..., alias="PASSWORD", description="Password")
    username: str = Field(..., alias="USERNAME", description="User full name")
    email: EmailStr = Field(..., alias="EMAIL", description="Email address")
    phone: str = Field(..., alias="PHONE", description="Phone number")
    department: str = Field(..., alias="DEPARTMENT", description="Department")


class UserLoginResponse(BaseModel):
    """User login response model"""
    supplier_code: str
    supplier_plant_code: str
    packing_station: str
    user_id: str
    username: str
    password: str
    email_id: str
    group_id: str
    group_name: str
    created_by: str
    created_on: str


class ApiResponse(BaseModel):
    """Generic API response"""
    success: bool
    message: str
    data: Optional[dict] = None
